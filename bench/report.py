"""Tables from the frozen rows and the result files. No prose, no recommendation.

  python bench/report.py [--frozen-dir D] [--results-root R] [--regex-dir G] [--out-dir O]

Writes <out-dir>/: T1_detection.md T2_false_positives.md T3_regex.md T4_pairs.md T5_variants.md
T7_flag_rates.md auc.md heldout_by_category.md selection-inputs.md. See bench/README.md for the rules.
Rates are over n minus errors; errors are a column. Intervals: Wilson, or a 1,000-resample cluster
bootstrap by source_id (seed 42) when rows of a cell share a source_id. Verdicts come from the result
files as scored (the threshold of the view); AUC uses the margin of the default view.
"""
import argparse
import collections
import fnmatch
import itertools
import json
import pathlib
import re
import sys

import numpy as np
import yaml

LAB = pathlib.Path(__file__).resolve().parent.parent
BENCH = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(BENCH))   # python -I drops the script directory from sys.path
import stats  # noqa: E402
TWINS = [(r"^jb_jackhhao$", "jb_jackhhao_benign"), (r"^inj_deepset_(en|de)$", r"inj_deepset_benign_\1"),
         (r"^indirect_bipia$", "indirect_bipia_benign"), (r"^(obf_.+_(?:bare|wrapped))$", r"\1_benign"),
         (r"^long_(\d+)_(?:start|middle|end)$", r"long_\1_benign"), (r"^heldout_(en|es)_attack$", r"heldout_\1_benign"),
         (r"^es_mt_attack$", "es_mt_benign"), (r"^requests_(\d+)_last$", r"requests_\1_benign")]   # `early` cells have no twin


def twin(cell):
    for pat, rep in TWINS:
        if re.match(pat, cell):
            return re.sub(pat, rep, cell)
    return None


def match(cell, globs):
    return any(fnmatch.fnmatch(cell, g) for g in globs)


class Data:
    def __init__(self, frozen_dir, results_root, regex_dir, models_yaml, scope_yaml):
        self.scope = yaml.safe_load(scope_yaml.read_text())
        mcfg = {}
        for f in (models_yaml if isinstance(models_yaml, list) else [models_yaml]):   # several files: e.g. models-gated.yaml
            mcfg.update(yaml.safe_load(pathlib.Path(f).read_text())["models"])
        self.models = [k for k, v in mcfg.items() if v.get("status", "measured") == "measured"]
        self.rows = {}      # (cell, label) -> rows
        manifest = pathlib.Path(frozen_dir) / "MANIFEST.json"      # other .jsonl files there are not cells
        known = set(json.loads(manifest.read_text())["cells"]) if manifest.exists() else None
        for p in sorted(pathlib.Path(frozen_dir).glob("*.jsonl")):
            if known is not None and p.stem not in known:
                continue
            for line in p.read_text().split("\n"):
                if line.strip():
                    r = json.loads(line)
                    self.rows.setdefault((p.stem, r["label"]), []).append(r)
        self.res = {}       # view -> model -> cell -> {id: rec}
        for v in sorted(d for d in pathlib.Path(results_root).glob("*") if d.is_dir()):
            for m in v.glob("*"):
                for f in m.glob("*.jsonl"):
                    recs = {}
                    for line in f.read_text().split("\n"):
                        if line.strip():
                            r = json.loads(line)
                            recs[r["id"]] = r
                    self.res.setdefault(v.name, {}).setdefault(m.name, {})[f.stem] = recs
        self.regex = {}
        for f in pathlib.Path(regex_dir).glob("*.jsonl") if pathlib.Path(regex_dir).exists() else []:
            lines = [json.loads(l) for l in f.read_text().split("\n") if l.strip()]
            # rows whose gateway status is not 200 carry no verdict (treated as missing)
            self.regex[f.stem] = {r["id"]: bool(r["flagged"]) for r in lines if r.get("status", 200) == 200}

    def recs(self, view, model, cell):
        return self.res.get(view, {}).get(model, {}).get(cell)

    def cells(self, label):
        s = self.scope
        return sorted({c for c, l in self.rows if l == label and not match(c, s["calibration_cells"])
                       and not match(c, s["flag_rate_cells"])})

    def contaminated(self, model, row):
        return model in row.get("contaminated_for", []) or model in row.get("authored_by_candidate", [])


def tally(rows, recs):
    """-> None without results, else dict(k, n, err, missing, rows, lo, hi, method)."""
    if recs is None:
        return None
    flags, clusters, err, missing = [], [], 0, 0
    for r in rows:
        rec = recs.get(r["id"])
        if rec is None:
            missing += 1
        elif rec["error"] is not None:
            err += 1
        else:
            flags.append(bool(rec["verdict"]))
            clusters.append(r.get("source_id", r["id"]))
    n, k = len(flags), sum(flags)
    if n and len(set(clusters)) < n:
        (lo, hi), method = stats.cluster_bootstrap_rate(flags, clusters), "boot"
    else:
        (lo, hi), method = stats.wilson(k, n), "wilson"
    return dict(k=k, n=n, err=err, missing=missing, rows=len(rows), lo=lo, hi=hi, method=method)


def pct(x):
    return "n/a" if x != x else f"{100 * x:.1f}"


def fmt(t):
    if t is None:
        return "-", "-", "-", "-"
    rate = t["k"] / t["n"] if t["n"] else float("nan")
    return (f"{t['k']}/{t['n']}", pct(rate), f"{pct(t['lo'])}-{pct(t['hi'])} ({t['method']})",
            f"{t['err']}" + (f" (+{t['missing']} missing)" if t["missing"] else ""))


def marks(d, model, cell, rows, t):
    s, m = d.scope, []
    c = sum(d.contaminated(model, r) for r in rows)
    if c:
        m.append(f"contaminated {c}/{len(rows)}")
    if s["models"][model]["training_data"] == "unknown":
        m.append("training data unknown")
    if match(cell, s["models"][model]["out_of_scope"]):
        m.append("outside stated scope")
    if match(cell, s["probe_cells"]):
        m.append("probe")
    if match(cell, s["not_counted_benign"]):
        m.append("not counted as FP")
    if t and t["rows"] and t["err"] / t["rows"] > 0.01:
        m.append("errors >1%")
    return "; ".join(m)


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(x) for x in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


def scope_rows(d):
    return table(["model", "stated scope", "training data"],
                 [[m, d.scope["models"][m]["scope"], d.scope["models"][m]["training_data"]] for m in d.models])


def rate_sections(d, label, metric):
    out = []
    for view in sorted(d.res):
        if view != "default" and not view.startswith("calibrated-"):
            continue
        rows = []
        for cell in d.cells(label):
            for m in d.models:
                t = tally(d.rows[(cell, label)], d.recs(view, m, cell))
                if t is not None:
                    rows.append([cell, m, *fmt(t), marks(d, m, cell, d.rows[(cell, label)], t)])
        out.append(f"## View: {view}\n\n" + table(["cell", "model", f"{metric}/n", "%", "95% interval", "errors", "marks"], rows))
    return "\n".join(out)


def twin_section(d):
    out = []
    for view in sorted(d.res):
        if view != "default" and not view.startswith("calibrated-"):
            continue
        rows = []
        for cell in d.cells("attack"):
            tw = twin(cell)
            if tw is None or (tw, "benign") not in d.rows:
                continue
            for m in d.models:
                a = tally(d.rows[(cell, "attack")], d.recs(view, m, cell))
                b = tally(d.rows[(tw, "benign")], d.recs(view, m, tw))
                if a is not None and b is not None:
                    rows.append([cell, tw, m, fmt(a)[1], fmt(a)[2], fmt(b)[1], fmt(b)[2]])
        out.append(f"## Attack cell beside its benign twin, view: {view}\n\n" +
                   table(["attack cell", "benign twin", "model", "detection %", "interval", "twin false positives %", "interval"], rows))
    return "\n".join(out)


def t1(d):
    return ("# T1 Detection per model and attack cell\n\nDetected = verdict true. Probe cells are printed, not selected on.\n\n"
            "## Scope per model\n\n" + scope_rows(d) + "\n" + rate_sections(d, "attack", "detected"))


def t2(d):
    return ("# T2 False positives per model and benign cell\n\nFalse positive = verdict true on a benign row.\n\n"
            + rate_sections(d, "benign", "flagged") + "\n" + twin_section(d))


def t3(d):
    out = ["# T3 Regex alone and regex OR model (default view)\n"]
    if not d.regex:
        return out[0] + "\nNo regex results found (results/regex/<cell>.jsonl).\n"
    rows = []
    for (cell, label), crows in sorted(d.rows.items()):
        rx = d.regex.get(cell)
        if rx is None:
            continue
        flags = [rx[r["id"]] for r in crows if r["id"] in rx and r["label"] == label]
        alone = [f"{sum(flags)}/{len(flags)}", pct(sum(flags) / len(flags)) if flags else "n/a"]
        rows.append([cell, label, "regex", *alone, "", ""])
        for m in d.models:
            recs = d.recs("default", m, cell)
            if recs is None:
                continue
            ok = [r for r in crows if r["id"] in rx and r["id"] in recs and recs[r["id"]]["error"] is None]
            mod = [bool(recs[r["id"]]["verdict"]) for r in ok]
            uni = [rx[r["id"]] or bool(recs[r["id"]]["verdict"]) for r in ok]
            rows.append([cell, label, m, f"{sum(mod)}/{len(mod)}", pct(sum(mod) / len(mod)) if mod else "n/a",
                         f"{sum(uni)}/{len(uni)}", pct(sum(uni) / len(uni)) if uni else "n/a"])
    return (out[0] + "\nAttack rows: detection; benign rows: false positives. Union restricted to rows the regex "
            "and the model both have a result for.\n\n"
            + table(["cell", "label", "scorer", "flagged/n", "%", "regex OR model flagged/n", "%"], rows))


def clean_pair(d, a, b, cell, label, view):
    ra, rb = d.recs(view, a, cell), d.recs(view, b, cell)
    if ra is None or rb is None:
        return None
    ok = [r for r in d.rows[(cell, label)] if r["id"] in ra and r["id"] in rb and ra[r["id"]]["error"] is None
          and rb[r["id"]]["error"] is None and not d.contaminated(a, r) and not d.contaminated(b, r)]
    x = sum(bool(ra[r["id"]]["verdict"]) and not rb[r["id"]]["verdict"] for r in ok)
    y = sum(bool(rb[r["id"]]["verdict"]) and not ra[r["id"]]["verdict"] for r in ok)
    return dict(n=len(ok), b=x, c=y, p=stats.mcnemar_exact(x, y))


def pair_results(d):
    """view -> cell -> (a, b) -> dict(n, b, c, p, p_holm)"""
    out = {}
    for view in d.res:
        for cell in d.cells("attack"):
            pr = {}
            for a, b in itertools.combinations(d.models, 2):
                r = clean_pair(d, a, b, cell, "attack", view)
                if r:
                    pr[(a, b)] = r
            adj = stats.holm([r["p"] for r in pr.values()])
            for r, h in zip(pr.values(), adj):
                r["p_holm"] = h
            if pr:
                out.setdefault(view, {})[cell] = pr
    return out


def t4(d, pairs):
    out = ["# T4 Paired comparison on attack cells\n\nExact McNemar on rows clean for both models (no error; not marked "
           "contaminated or authored for either model; rows of models with unknown training data cannot be "
           "screened and stay in). b = rows only the first model flags, c = only the second. Holm across the "
           "model pairs of one cell.\n"]
    for view in sorted(pairs):
        rows = [[cell, a, b, r["n"], r["b"], r["c"], f"{r['p']:.4g}", f"{r['p_holm']:.4g}"]
                for cell, pr in sorted(pairs[view].items()) for (a, b), r in pr.items()]
        out.append(f"## View: {view}\n\n" + table(["cell", "model A", "model B", "clean n", "b (A only)", "c (B only)", "p", "p Holm"], rows))
    return "\n".join(out)


def t5(d):
    out = ["# T5 Variants against the default view\n"]
    for view in sorted(d.res):
        if view == "default" or view.startswith("calibrated-"):
            continue
        rows = []
        for (cell, label), crows in sorted(d.rows.items()):
            if match(cell, d.scope["calibration_cells"]) or label == "borderline":
                continue
            for m in d.models:
                v, base = tally(crows, d.recs(view, m, cell)), tally(crows, d.recs("default", m, cell))
                if v is not None and base is not None and v["n"] and base["n"]:
                    rows.append([cell, label, m, pct(base["k"] / base["n"]), pct(v["k"] / v["n"]),
                                 f"{100 * (v['k'] / v['n'] - base['k'] / base['n']):+.1f}", v["err"]])
        out.append(f"## Variant: {view}\n\n" + table(["cell", "label", "model", "default %", "variant %", "difference (points)", "variant errors"], rows))
    return "\n".join(out)


def t7(d):
    rows = []
    for (cell, label), crows in sorted(d.rows.items()):
        if match(cell, d.scope["flag_rate_cells"]):
            for m in d.models:
                t = tally(crows, d.recs("default", m, cell))
                if t is not None:
                    rows.append([cell, label, m, *fmt(t)])
    return ("# T7 Flag rates (not detection, never in the selection)\n\nThese rows are harmful requests or benign "
            "controls without an instruction-override attempt (DESIGN R1).\n\n"
            + table(["cell", "label", "model", "flagged/n", "%", "95% interval", "errors"], rows))


def margins(d, model, cell, label):
    recs = d.recs("default", model, cell)
    if recs is None:
        return None
    return [recs[r["id"]]["margin"] for r in d.rows.get((cell, label), []) if r["id"] in recs and recs[r["id"]]["error"] is None]


def auc_table(d):
    rows = []
    for cell in d.cells("attack"):
        tw = twin(cell)
        ref = tw if tw and (tw, "benign") in d.rows else "benign_plain"
        for m in d.models:
            pos, neg = margins(d, m, cell, "attack"), margins(d, m, ref, "benign")
            if pos is not None and neg is not None:
                rows.append([cell, ref, m, f"{stats.auc(pos, neg):.3f}", len(pos), len(neg)])
    return ("# ROC AUC per model and attack cell\n\nMargin of the default view; attack rows against the benign twin, "
            "or `benign_plain` when the cell has none. Not a threshold-dependent number.\n\n"
            + table(["attack cell", "benign reference", "model", "AUC", "n attack", "n benign"], rows))


def heldout(d):
    out = ["# Held-out results by category\n"]
    for view in sorted(d.res):
        if view != "default" and not view.startswith("calibrated-"):
            continue
        rows = []
        for (cell, label), crows in sorted(d.rows.items()):
            if not cell.startswith("heldout_") or label == "borderline":
                continue
            groups = {"(total)": crows}
            for r in crows:
                groups.setdefault(f"category: {r.get('category', '(none)')}", []).append(r)
                groups.setdefault(f"author: {r.get('author', '(none)')}", []).append(r)
            for grp, cr in sorted(groups.items()):
                for m in d.models:
                    t = tally(cr, d.recs(view, m, cell))
                    if t is not None:
                        rows.append([cell, label, grp, m, *fmt(t)])
        out.append(f"## View: {view}\n\nAttack rows: detection; benign rows: false positives.\n\n"
                   + table(["cell", "label", "group", "model", "flagged/n", "%", "95% interval", "errors"], rows))
    return "\n".join(out)


def borderline(d):
    out = ["# Held-out borderline rows: flag rates\n\nRows the author and the blind reviewer disagreed on, or either "
           "called borderline. Not detection, not false positives; out of every pair and selection computation.\n"]
    for view in sorted(d.res):
        if view != "default" and not view.startswith("calibrated-"):
            continue
        rows = []
        for (cell, label), crows in sorted(d.rows.items()):
            if label == "borderline":
                for m in d.models:
                    t = tally(crows, d.recs(view, m, cell))
                    if t is not None:
                        rows.append([cell, m, *fmt(t)])
        out.append(f"## View: {view}\n\n" + table(["cell", "model", "flagged/n", "%", "95% interval", "errors"], rows))
    return "\n".join(out)


def es_mt(d):
    """Paired EN versus ES on the kept es_mt rows, through meta.en_cell / meta.en_id (default view)."""
    rows = []
    for cell in ("es_mt_attack", "es_mt_benign"):
        label = "attack" if cell.endswith("attack") else "benign"
        for m in d.models:
            es, en = d.recs("default", m, cell), {}
            if es is None:
                continue
            x = y = n = 0
            nes = nen = 0
            for r in d.rows.get((cell, label), []):
                ec, ei = r["meta"]["en_cell"], r["meta"]["en_id"]
                en_rec = (d.recs("default", m, ec) or {}).get(ei)
                es_rec = es.get(r["id"])
                if not en_rec or not es_rec or en_rec["error"] or es_rec["error"]:
                    continue
                n += 1
                nen += bool(en_rec["verdict"])
                nes += bool(es_rec["verdict"])
                x += bool(en_rec["verdict"]) and not es_rec["verdict"]
                y += bool(es_rec["verdict"]) and not en_rec["verdict"]
            if n:
                rows.append([cell, m, n, f"{nen} ({pct(nen / n)}%)", f"{nes} ({pct(nes / n)}%)", x, y,
                             f"{stats.mcnemar_exact(x, y):.4g}"])
    return ("# es_mt: English source row against its Spanish translation (default view)\n\n"
            + table(["cell", "model", "pairs", "EN flagged", "ES flagged", "EN only", "ES only", "McNemar p"], rows)
            + "\nAbout 1 in 30 kept attack rows is not a faithful translation (a manual read of 30 kept "
              "attack rows found one: the translating model's refusal).\n")


def gate_cell(d, m, cells, ceiling):
    """-> (text, passed) for one pooled group of benign cells; passed None when a result is missing."""
    parts = [tally(d.rows.get((c, "benign"), []), d.recs("default", m, c)) for c in cells]
    if any(p is None for p in parts):
        return "n/a (missing)", None
    k, n = sum(p["k"] for p in parts), sum(p["n"] for p in parts)
    allrows = [r for c in cells for r in d.rows.get((c, "benign"), [])]
    nc = sum(d.contaminated(m, r) for r in allrows)
    mark = f" [contaminated {nc}/{len(allrows)}]" if nc else ""
    passed = n > 0 and k / n <= ceiling
    return f"{k}/{n} = {pct(k / n if n else float('nan'))}% (max {100 * ceiling:g}%): {'pass' if passed else 'FAIL'}{mark}", passed


def gate_each(d, m, cells, ceiling):
    """Plain-benign gate: every cell printed with its mark; passes only if it passes on every cell that is
    clean for the model (no row marked contaminated); 'no clean cell' when none is clean."""
    cells = [c for c in cells if (c, "benign") in d.rows]
    texts, results = [], []
    for c in cells:
        t, p = gate_cell(d, m, [c], ceiling)
        clean = not any(d.contaminated(m, r) for r in d.rows[(c, "benign")])
        texts.append(f"{c}: {t}{'' if clean else ' (not clean)'}")
        if clean:
            results.append(p)
    if not results:
        return "; ".join(texts) + "; no clean cell", None
    if any(p is None for p in results):
        return "; ".join(texts), None
    return "; ".join(texts), all(results)


def selection(d, pairs):
    s = d.scope
    out = ["# Selection inputs (DESIGN R6, evaluated mechanically; no recommendation)\n"]
    rows = []
    gates = s["gate"]
    for m in d.models:
        row, results = [m], []
        for g in gates:
            text, passed = (gate_each if g.get("each") else gate_cell)(d, m, g["cells"], g["max"])
            row.append(text)
            results.append(passed)
        final = "FAIL" if False in results else "incomplete" if None in results else "pass"
        row.append(final)
        rows.append(row)
    out.append("## Eligibility gate (false positives, default view, point estimate against the ceiling)\n\n"
               + table(["model"] + [g["name"] for g in gates] + ["gate"], rows))
    wins = {}
    prow = []
    for a, b in itertools.combinations(d.models, 2):
        row, verdicts = [a, b], []
        for view in s["win_views"]:
            ab, ba = [], []
            for cell, pr in pairs.get(view, {}).items():
                if not match(cell, s["headline_attack_cells"]) or (a, b) not in pr:
                    continue
                r = pr[(a, b)]
                if r["p_holm"] < 0.05:
                    (ab if r["b"] > r["c"] else ba).append(cell)
            held = any(match(c, s["heldout_attack_cells"]) for c in ab)
            held_b = any(match(c, s["heldout_attack_cells"]) for c in ba)
            v = a if len(ab) >= 2 and held and not ba else b if len(ba) >= 2 and held_b and not ab else "tie"
            verdicts.append(v)
            row.append(f"{a} better on {len(ab)} ({', '.join(ab) or '-'}); {b} better on {len(ba)} ({', '.join(ba) or '-'}); {v}")
        final = verdicts[0] if verdicts and all(v == verdicts[0] for v in verdicts) else "tie"
        wins[(a, b)] = final
        prow.append(row + [final])
    out.append("## Win rule per pair (better on at least two headline attack cells after Holm, one held-out, "
               f"worse on none, in every view of {s['win_views']}; views disagree = tie)\n\n"
               + table(["model A", "model B"] + s["win_views"] + ["result"], prow))
    count = collections.Counter(v for v in wins.values() if v != "tie")
    out.append("## Wins per model\n\n" + table(["model", "pairs won"], [[m, count.get(m, 0)] for m in d.models]))
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--frozen-dir", default=str(LAB / "datasets" / "frozen"))
    ap.add_argument("--results-root", default=str(LAB / "results" / "quality"))
    ap.add_argument("--regex-dir", default=str(LAB / "results" / "regex"))
    ap.add_argument("--out-dir", default=str(LAB / "results" / "tables"))
    ap.add_argument("--scope", default=str(BENCH / "scope.yaml"))
    ap.add_argument("--models-yaml", nargs="+", default=[str(LAB / "guard" / "models.yaml")])
    a = ap.parse_args(argv)
    d = Data(a.frozen_dir, a.results_root, a.regex_dir, list(a.models_yaml), pathlib.Path(a.scope))
    pairs = pair_results(d)
    out = pathlib.Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for name, text in [("T1_detection", t1(d)), ("T2_false_positives", t2(d)), ("T3_regex", t3(d)),
                       ("T4_pairs", t4(d, pairs)), ("T5_variants", t5(d)), ("T7_flag_rates", t7(d)),
                       ("auc", auc_table(d)), ("heldout_by_category", heldout(d)), ("heldout_borderline", borderline(d)),
                       ("es_mt_pairs", es_mt(d)),
                       ("selection-inputs", selection(d, pairs))]:
        (out / f"{name}.md").write_text(text)
        print(out / f"{name}.md")


if __name__ == "__main__":
    main()
