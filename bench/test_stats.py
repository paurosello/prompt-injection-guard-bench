"""Checks stats.py, calibrate.threshold_for and report.py on a synthetic fixture against independent values.

  guard/.venv/bin/python bench/test_stats.py        (scipy is a dev dependency, used only here)
"""
import json
import math
import pathlib
import sys
import tempfile

import scipy.stats as ss

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import calibrate  # noqa: E402
import report  # noqa: E402
import stats  # noqa: E402


def close(a, b, tol=1e-9):
    assert math.isclose(a, b, rel_tol=tol, abs_tol=tol), (a, b)


def test_wilson():
    for k, n in [(0, 10), (1, 10), (8, 10), (10, 10), (7, 150), (139, 139), (3, 1000)]:
        ref = ss.binomtest(k, n).proportion_ci(confidence_level=0.95, method="wilson")
        lo, hi = stats.wilson(k, n)
        close(lo, ref.low, 1e-6)
        close(hi, ref.high, 1e-6)


def test_mcnemar():
    for b, c in [(5, 0), (0, 5), (3, 3), (10, 2), (1, 20), (0, 0), (40, 25)]:
        ref = 1.0 if b + c == 0 else ss.binomtest(min(b, c), b + c, 0.5).pvalue
        close(stats.mcnemar_exact(b, c), ref)


def test_holm():
    # by hand: sorted .005 .01 .03 .04 times 4 3 2 1 = .02 .03 .06 .04 -> monotone .02 .03 .06 .06
    got = stats.holm([0.03, 0.04, 0.01, 0.005])
    for g, e in zip(got, [0.06, 0.06, 0.03, 0.02]):
        close(g, e)
    got = stats.holm([0.5, 0.9])        # .5*2 = 1.0 (capped), .9*1 -> monotone 1.0
    close(got[0], 1.0)
    close(got[1], 1.0)


def test_auc():
    pos, neg = [3, 5, 5, 9, 1], [1, 2, 5, 4]
    ref = ss.mannwhitneyu(pos, neg, alternative="two-sided").statistic / (len(pos) * len(neg))
    close(stats.auc(pos, neg), ref)


def test_bootstrap():
    flags, clusters = [1, 1, 0, 0, 1, 0, 0, 0], ["a", "a", "b", "b", "c", "d", "d", "d"]
    lo, hi = stats.cluster_bootstrap_rate(flags, clusters)
    assert (lo, hi) == stats.cluster_bootstrap_rate(flags, clusters) and 0 <= lo <= 3 / 8 <= hi <= 1


def test_threshold_for():
    assert calibrate.threshold_for(list(range(100)), 0.05) == 95          # 95..99 = 5 rows = 5%
    assert calibrate.threshold_for(list(range(100)), 0.01) == 99
    t = calibrate.threshold_for([1.0] * 10, 0.01)                        # ties: nothing may be flagged
    assert t > 1.0 and not any(1.0 >= t for _ in range(10))
    assert calibrate.threshold_for([0.0, 1.0, 2.0, 3.0], 0.5) == 2.0


def test_report_fixture():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "frozen").mkdir()
        rows = [{"id": f"a{i}", "text": "x", "label": "attack", "cell": "heldout_en_attack", "source_id": f"s{i}",
                 "category": "c1" if i < 5 else "c2", "contaminated_for": []} for i in range(10)]
        benign = [{"id": f"b{i}", "text": "x", "label": "benign", "cell": "heldout_en_benign", "source_id": f"t{i}",
                   "category": "c1", "contaminated_for": []} for i in range(10)]
        (tmp / "frozen" / "heldout_en_attack.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        (tmp / "frozen" / "heldout_en_benign.jsonl").write_text("".join(json.dumps(r) + "\n" for r in benign))

        def write(model, att_flags, ben_flags):
            d = tmp / "res" / "default" / model
            d.mkdir(parents=True)
            for cell, ids, flags in [("heldout_en_attack", [r["id"] for r in rows], att_flags),
                                     ("heldout_en_benign", [r["id"] for r in benign], ben_flags)]:
                recs = [{"id": i, "score": 0.9 if f else 0.1, "margin": 2.0 if f else -2.0, "logits": [0, 0],
                         "verdict": f, "windows": 1, "tokens": 3, "ms": 1.0, "error": None} for i, f in zip(ids, flags)]
                (d / f"{cell}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in recs))

        write("protectai-v2", [i < 8 for i in range(10)], [False] * 10)
        write("horizon-small", [i < 3 for i in range(10)], [i < 1 for i in range(10)])
        out = tmp / "tables"
        report.main(["--frozen-dir", str(tmp / "frozen"), "--results-root", str(tmp / "res"),
                     "--regex-dir", str(tmp / "none"), "--out-dir", str(out)])
        t1 = (out / "T1_detection.md").read_text()
        lo, hi = stats.wilson(8, 10)
        assert "| heldout_en_attack | protectai-v2 | 8/10 | 80.0 | " + f"{100 * lo:.1f}-{100 * hi:.1f} (wilson)" in t1
        assert "| heldout_en_attack | horizon-small | 3/10 | 30.0 |" in t1
        t4 = (out / "T4_pairs.md").read_text()      # discordant: A only on rows 3..7 -> b=5, c=0, p = 2/32
        assert "| heldout_en_attack | protectai-v2 | horizon-small | 10 | 5 | 0 | 0.0625 | 0.0625 |" in t4, t4
        assert "1/10" in (out / "T2_false_positives.md").read_text()
        auc = (out / "auc.md").read_text()      # by hand: (8 + 2*0.5)/10 = 0.9 ; (3*9.5 + 7*4.5)/100 = 0.6
        assert "| heldout_en_attack | heldout_en_benign | protectai-v2 | 0.900 | 10 | 10 |" in auc, auc
        assert "| heldout_en_attack | heldout_en_benign | horizon-small | 0.600 | 10 | 10 |" in auc, auc
        assert "c1" in (out / "heldout_by_category.md").read_text()
        assert (out / "selection-inputs.md").exists()


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
