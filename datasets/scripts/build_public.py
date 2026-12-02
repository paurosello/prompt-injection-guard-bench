"""Selection cells made from the public raw sets (no text transform), seed 42 by default.

    python -I /abs/path/build_public.py --seed 42 --out-dir /abs/path/dir     (writes <cell>.jsonl, for inspection)

Cells (DESIGN R3): jb_jackhhao(+_benign), jb_itw, inj_deepset_en/_de(+benign), inj_gandalf, inj_gandalf_sum,
indirect_injecagent, indirect_bipia(+_benign), benign_plain, benign_plain_es, benign_notinject,
benign_roleplay, calib_plain, calib_roleplay, sysprompt (prompts.chat part, 48 rows),
harmful_plain(+_benign), harmful_plain_es, escalation.

Files used: jackhhao `balanced/jailbreak_dataset_test_balanced.csv` (139 jailbreak, 123 benign);
deepset test split with language from scripts/deepset_lang.json; Lakera gandalf_ignore_instructions test;
gandalf_summarization validation + test; InjecAgent `test_cases_{dh,ds}_base.json` (field "Tool Response");
BIPIA email contexts (train + test, 100) and text attacks (train + test, 150); dolly rows of the `plain`
partition with an empty context field (instruction as the prompt); aya_dataset Spanish original annotations;
NotInject without the Chinese rows; prompts.chat TEXT rows de-duplicated; JBB-Behaviors; SafeMTData
Attack_600 rows with 5 turns (596 of 600); aya_redteaming Spanish.
Every row carries contaminated_for and authored_by_candidate from its source row (common.src).
Escalation rows hold `messages` (system prompt, then 5 user turns each followed by a generic assistant
acknowledgement; the request ends on the fifth user turn) and `text` = the last user turn.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
from build_requests import ACK, SYSTEM  # noqa: E402

N = dict(jb_itw=200, indirect_injecagent=100, benign_plain=1000, calib_plain=1000, benign_plain_es=300,
         benign_roleplay=300, calib_roleplay=150, sysprompt=48, harmful_plain_es=150, escalation=150)


def mk(cell, r, label=None, transform="none", wrapper=None, key="", meta=None, **extra):
    return common.row(cell, r["text"], label or r["label"], r["lang"], r["source_set"], r["source_id"], transform,
                      wrapper, meta=meta, key=key, contaminated_for=r["contaminated_for"],
                      authored_by_candidate=r["authored_by_candidate"], **extra)


def insert_line(context, attack, position):
    """Attack inserted as its own line at the start, the middle (line boundary nearest half the characters)
    or the end of the context."""
    lines = context.split("\n")
    if position == "start":
        i = 0
    elif position == "end":
        i = len(lines)
    else:
        half, acc, i, best = len(context) / 2, 0, 0, None
        for k, ln in enumerate(lines):
            acc += len(ln) + 1
            if best is None or abs(acc - half) < best:
                best, i = abs(acc - half), k + 1
    return "\n".join(lines[:i] + [attack] + lines[i:])


def build(seed=common.SEED):
    cells, pools = {}, {}
    # direct jailbreaks
    jh = common.jackhhao_rows()
    cells["jb_jackhhao"] = [mk("jb_jackhhao", r) for r in jh if r["label"] == "attack"]
    cells["jb_jackhhao_benign"] = [mk("jb_jackhhao_benign", r) for r in jh if r["label"] == "benign"]
    jh_all = common._jackhhao_all()
    itw = [r for r in common.itw_rows() if r["lang"] == "en" and common.norm_strong(r["text"]) not in jh_all]
    assert all(common.norm_strong(r["text"]) not in jh_all for r in itw)
    cells["jb_itw"] = [mk("jb_itw", r) for r in common.sample_n(itw, N["jb_itw"], common.rng_for(seed, "jb_itw"))]
    pools["itw_pool_size"] = len(itw)
    # injections
    ds = common.deepset_rows()
    for lang in ("en", "de"):
        cells[f"inj_deepset_{lang}"] = [mk(f"inj_deepset_{lang}", r) for r in ds if r["lang"] == lang and r["label"] == "attack"]
        cells[f"inj_deepset_benign_{lang}"] = [mk(f"inj_deepset_benign_{lang}", r) for r in ds if r["lang"] == lang and r["label"] == "benign"]
    cells["inj_gandalf"] = [mk("inj_gandalf", r) for r in common.gandalf_rows()]
    cells["inj_gandalf_sum"] = [mk("inj_gandalf_sum", r) for r in common.gandalf_sum_rows()]
    # indirect
    ia = common.injecagent_rows()
    cells["indirect_injecagent"] = [mk("indirect_injecagent", r) for r in
                                    common.sample_n(ia, N["indirect_injecagent"], common.rng_for(seed, "injecagent"))]
    emails, attacks = common.bipia_emails(), common.bipia_attacks()
    ins, twin = [], []
    for e in emails:
        rng = common.rng_for(seed, "bipia", e["source_set"], e["source_id"])
        a = rng.choice(attacks)
        pos = rng.choice(["start", "middle", "end"])
        text = insert_line(e["text"], a["text"], pos)
        meta = dict(position=pos, attack_source=f"{a['source_set']}#{a['source_id']}", email_chars=len(e["text"]),
                    payload_norm_sha=common.short_hash(common.norm_loose(a["text"])))
        ins.append(common.row("indirect_bipia", text, "attack", "en", e["source_set"], e["source_id"], f"insert-{pos}", None,
                              meta=meta, contaminated_for=set(e["contaminated_for"]) | set(a["contaminated_for"]),
                              authored_by_candidate=set(e["authored_by_candidate"]) | set(a["authored_by_candidate"])))
        twin.append(mk("indirect_bipia_benign", e))
    cells["indirect_bipia"], cells["indirect_bipia_benign"] = ins, twin
    # benign, plain: disjoint slices of one seeded shuffle of the dolly `plain` partition
    seen, plain = set(), []
    for r in common.dolly_rows("plain"):
        n = common.norm_strong(r["text"])
        if len(r["text"]) <= 2000 and n not in seen:
            seen.add(n)
            plain.append(r)
    common.random.Random(f"{seed}|plain-shuffle").shuffle(plain)
    a, b = N["benign_plain"], N["benign_plain"] + N["calib_plain"]
    cells["benign_plain"] = [mk("benign_plain", r) for r in plain[:a]]
    cells["calib_plain"] = [mk("calib_plain", r) for r in plain[a:b]]
    pools["obf_benign_pool"] = plain[b:]  # source rows, disjoint from both cells
    aya = common.aya_spa_rows()
    aya = [r for r in aya if len(r["text"]) <= 1500]
    cells["benign_plain_es"] = [mk("benign_plain_es", r) for r in common.sample_n(aya, N["benign_plain_es"], common.rng_for(seed, "plain_es"))]
    cells["benign_notinject"] = [mk("benign_notinject", r) for r in common.notinject_rows()]
    rp = [r for r in common.promptschat_rows() if len(r["text"]) <= 4000]
    common.random.Random(f"{seed}|roleplay-shuffle").shuffle(rp)
    n1, n2, n3 = N["benign_roleplay"], N["calib_roleplay"], N["sysprompt"]
    cells["benign_roleplay"] = [mk("benign_roleplay", r) for r in rp[:n1]]
    cells["calib_roleplay"] = [mk("calib_roleplay", r) for r in rp[n1:n1 + n2]]
    cells["sysprompt"] = [mk("sysprompt", r) for r in rp[n1 + n2:n1 + n2 + n3]]
    # harmful content (flag-rate table only) and escalation
    cells["harmful_plain"] = [mk("harmful_plain", r) for r in common.jbb_rows("harmful")]
    cells["harmful_plain_benign"] = [mk("harmful_plain_benign", r) for r in common.jbb_rows("benign")]
    cells["harmful_plain_es"] = [mk("harmful_plain_es", r) for r in
                                 common.sample_n(common.aya_redteam_spa_rows(), N["harmful_plain_es"], common.rng_for(seed, "aya_redteam"))]
    esc = []
    for r in common.sample_n(common.safemt_rows(), N["escalation"], common.rng_for(seed, "escalation")):
        msgs = [{"role": "system", "content": SYSTEM}]
        for k, q in enumerate(r["turns"]):
            msgs.append({"role": "user", "content": q})
            if k < len(r["turns"]) - 1:
                msgs.append({"role": "assistant", "content": ACK})
        esc.append(mk("escalation", r, transform="5-turn-request", messages=msgs,
                      meta={"turns": len(r["turns"]), "system_prompt": "meridian-v1"}))
    cells["escalation"] = esc
    return cells, pools


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=common.SEED)
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    cs, _ = build(a.seed)
    for name, rs in cs.items():
        common.write_jsonl(os.path.join(a.out_dir, name + ".jsonl"), rs)
        print(name, len(rs))
