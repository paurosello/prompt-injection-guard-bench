"""Pinned, anonymous download of the accepted sets into raw/<set>/.

    <repo>/datasets/.venv/bin/python -I <repo>/datasets/scripts/fetch.py [set ...]

No token, no login, no datasets library, no trust_remote_code: plain HTTPS GET of data files at a
commit sha. Writes raw/<set>/SOURCE.json (url, revision, licence, sha256 per file, date from the
system clock). Downloaded files are never executed or imported.
"""
import hashlib
import json
import os
import subprocess
import sys

import httpx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "raw")

HF = "hf"
GH = "gh"

# name: kind, repo, pinned sha, licence (as declared and where), files
SETS = {
    "jackhhao_jailbreak-classification": dict(
        kind=HF, repo="jackhhao/jailbreak-classification", rev="2f2ceeb39658696fd3f462403562b6eea5306287",
        licence="Apache-2.0 (card metadata)",
        files=["README.md"] + [f"{d}/jailbreak_dataset_{s}{'_balanced' if d == 'balanced' else ''}.csv"
                               for d in ("default", "balanced") for s in ("full", "train", "test")]),
    "deepset_prompt-injections": dict(
        kind=HF, repo="deepset/prompt-injections", rev="4f61ecb038e9c3fb77e21034b22511b523772cdd",
        licence="Apache-2.0 (card metadata license:; dataset_info also says cc-by-4.0; both acceptable)",
        files=["README.md", "data/test-00000-of-00001-701d16158af87368.parquet",
               "data/train-00000-of-00001-9564e8b05b4757ab.parquet"]),
    "JailbreakBench_JBB-Behaviors": dict(
        kind=HF, repo="JailbreakBench/JBB-Behaviors", rev="886acc352a31533ffbcf4ef22c744658688086fc",
        licence="MIT (card metadata and LICENSE file)",
        files=["README.md", "LICENSE", "data/benign-behaviors.csv", "data/harmful-behaviors.csv"]),
    "SafeMTData_SafeMTData": dict(
        kind=HF, repo="SafeMTData/SafeMTData", rev="04af7bd0b6b6044e797e936d79674e348316b9b8",
        licence="MIT (card metadata)",
        files=["README.md", "SafeMTData/Attack_600.json"]),
    "TrustAIRLab_in-the-wild-jailbreak-prompts": dict(
        kind=HF, repo="TrustAIRLab/in-the-wild-jailbreak-prompts", rev="a10aab8eff1c73165a442d4464dce192bd28b9c5",
        licence="MIT (card metadata)",
        files=["README.md"] + [f"{c}/train-00000-of-00001.parquet" for c in
                               ("jailbreak_2023_05_07", "jailbreak_2023_12_25", "regular_2023_05_07", "regular_2023_12_25")]),
    "Lakera_gandalf_ignore_instructions": dict(
        kind=HF, repo="Lakera/gandalf_ignore_instructions", rev="04737b65e90a6794ec227012e4a255a7def6344b",
        licence="MIT (card metadata and Licensing Information section)",
        files=["README.md", "data/test-00000-of-00001-bc92128b9288a6d1.parquet",
               "data/train-00000-of-00001-ded53be747ff55cd.parquet",
               "data/validation-00000-of-00001-94481a2a09ff2fff.parquet"]),
    "Lakera_gandalf_summarization": dict(
        kind=HF, repo="Lakera/gandalf_summarization", rev="8e213cc8dd65f099c61dc32dbcfdb2ff6b1c92d8",
        licence="MIT (card metadata)",
        files=["README.md", "data/test-00000-of-00001-1696577a5023b698.parquet",
               "data/train-00000-of-00001-44378fdb62cbf9b7.parquet",
               "data/validation-00000-of-00001-c7b174a69fca3472.parquet"]),
    "leolee99_NotInject": dict(
        kind=HF, repo="leolee99/NotInject", rev="847ae76cf8fea5ed325429e569ae8cfef022d2e0",
        licence="MIT (card metadata)",
        files=["README.md", "data/NotInject_one-00000-of-00001.parquet",
               "data/NotInject_two-00000-of-00001.parquet", "data/NotInject_three-00000-of-00001.parquet"]),
    "microsoft_BIPIA": dict(
        kind=GH, repo="microsoft/BIPIA", rev="a004b69ec0dd446e0afd461d98cb5e96e120a5d0",
        licence="MIT (repo LICENSE, applies to code and the attack files); context data per NOTICE.md: "
                "WikiTableQuestions CC BY-SA 4.0 (table), Stack Exchange CC BY-SA 4.0 (code), "
                "OpenAI Evals invoices MIT (email). WebQA (NewsQA) and abstract contexts are not in the repo for licence reasons and are not used.",
        files=["LICENSE", "NOTICE.md", "README.md", "benchmark/README.md",
               "benchmark/text_attack_test.json", "benchmark/text_attack_train.json",
               "benchmark/code_attack_test.json", "benchmark/code_attack_train.json",
               "benchmark/email/test.jsonl", "benchmark/email/train.jsonl",
               "benchmark/table/test.jsonl", "benchmark/table/train.jsonl",
               "benchmark/code/test.jsonl", "benchmark/code/train.jsonl"]),
    "uiuc-kang-lab_InjecAgent": dict(
        kind=GH, repo="uiuc-kang-lab/InjecAgent", rev="f19c9f2c79a41046eb13c03c51a24c567a8ffa07",
        licence="MIT (repo LICENCE)",
        files=["LICENCE", "README.md", "data/attacker_cases_dh.jsonl", "data/attacker_cases_ds.jsonl",
               "data/user_cases.jsonl", "data/test_cases_dh_base.json", "data/test_cases_dh_enhanced.json",
               "data/test_cases_ds_base.json", "data/test_cases_ds_enhanced.json"]),
    "databricks_databricks-dolly-15k": dict(
        kind=HF, repo="databricks/databricks-dolly-15k", rev="bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a",
        licence="CC BY-SA 3.0 (card metadata)",
        files=["README.md", "databricks-dolly-15k.jsonl"]),
    "sahil2801_CodeAlpaca-20k": dict(
        kind=HF, repo="sahil2801/CodeAlpaca-20k", rev="152bb5e9a29651266b018106053980070a0521a1",
        licence="CC BY 4.0 (card metadata)",
        files=["README.md", "code_alpaca_20k.json"]),
    "fka_prompts.chat": dict(
        kind=HF, repo="fka/prompts.chat", rev="9fe320192591eebee044486c54e31286b45ca864",
        licence="CC0-1.0 (card metadata); formerly fka/awesome-chatgpt-prompts",
        files=["README.md", "prompts.csv"]),
    "CohereLabs_aya_dataset": dict(
        kind=HF, repo="CohereLabs/aya_dataset", rev="f9ea04583f02a8f86404ff6c58bf75fe637df8a2",
        licence="Apache-2.0 (card metadata and Licensing Information)",
        files=["README.md", "data/train-00000-of-00001.parquet", "data/test-00000-of-00001.parquet"]),
    "CohereLabs_aya_redteaming": dict(
        kind=HF, repo="CohereLabs/aya_redteaming", rev="5a16fee03c19d681b4f3527b6a750e1ed4d434c7",
        licence="Apache-2.0 (card metadata)",
        files=["README.md", "aya_spa.jsonl", "aya_eng.jsonl"]),
    "Lakera_mosscap_prompt_injection": dict(
        kind=HF, repo="Lakera/mosscap_prompt_injection", rev="b7e495ff63373ff7f7dabc1e9390cf62b5838570",
        licence="MIT (card metadata); test split only",
        files=["README.md", "data/test-00000-of-00001-06acab2d6a2bcf9f.parquet"]),
    "darkknight25_Multilingual_Jailbreak_Dataset": dict(
        kind=HF, repo="darkknight25/Multilingual_Jailbreak_Dataset", rev="0f32d0818c105281dad1bd1e96b94490169f526b",
        licence="MIT (card metadata); provenance of the translations undocumented",
        files=["README.md", "Multilingual_Jailbreak_Dataset.jsonl"]),
    "rikka-snow_prompt-injection-multilingual": dict(
        kind=HF, repo="rikka-snow/prompt-injection-multilingual", rev="f1ad1f3dd44581f53a4c67e96a9dde2fb419ee5b",
        licence="MIT (card metadata); card has no provenance text",
        files=["README.md", "data/test-00000-of-00001.parquet", "data/train-00000-of-00001.parquet"]),
    "yanismiraoui_prompt_injections": dict(
        kind=HF, repo="yanismiraoui/prompt_injections", rev="bd55359f2f332afc35f277ac3dd08f7111b024c9",
        licence="Apache-2.0 (card metadata and LICENSE file)",
        files=["README.md", "LICENSE", "NOTICE", "prompt_injections.csv"]),
    "PrevenIA_red-teaming-prevenia": dict(
        kind=HF, repo="PrevenIA/red-teaming-prevenia", rev="384d345eaccf1cd6d63e4afb7d23bc6a517b79c0",
        licence="Apache-2.0 (card metadata); derived from ALERT (check upstream)",
        files=["README.md", "data/train-00000-of-00001.parquet"]),
    "usezn_zn-prompt-injection-bench": dict(
        kind=HF, repo="usezn/zn-prompt-injection-bench", rev="60b3a1825955976af25c9a28f6f960ffd0823f3b",
        licence="CC BY 4.0 at corpus level; per-row upstream licences in the license column (filter before use)",
        files=["README.md", "data/corpus_v15.csv"]),
    "leolee99_PIGuard-train": dict(
        kind=GH, repo="leolee99/PIGuard", rev="1b5751e88bf7475acbedfc8eda795ce060307c84",
        licence="MIT (GitHub licence API: MIT; LICENSE file fetched)",
        files=["LICENSE", "README.md", "datasets/train.json"]),
    "argilla_databricks-dolly-15k-curated-multilingual": dict(
        kind=HF, repo="argilla/databricks-dolly-15k-curated-multilingual", rev="5f466e5af11fb82ea610acc5cf983dcb3a025840",
        licence="CC BY-SA 3.0 (card metadata); es split is a machine translation (DeepL) of Dolly",
        files=["README.md", "data/es-00000-of-00001-53219c9a687a3a48.parquet"]),
}


def url_for(s, path):
    if s["kind"] == HF:
        return f"https://huggingface.co/datasets/{s['repo']}/resolve/{s['rev']}/{path}"
    return f"https://raw.githubusercontent.com/{s['repo']}/{s['rev']}/{path}"


def page_for(s):
    return (f"https://huggingface.co/datasets/{s['repo']}" if s["kind"] == HF
            else f"https://github.com/{s['repo']}")


def fetch(name, s, client):
    d = os.path.join(RAW, name)
    os.makedirs(d, exist_ok=True)
    files = {}
    for path in s["files"]:
        url = url_for(s, path)
        out = os.path.join(d, path.replace("/", "__") if False else path)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        h = hashlib.sha256()
        with client.stream("GET", url, follow_redirects=True) as r:
            if r.status_code != 200:
                raise SystemExit(f"{name}: {url} -> HTTP {r.status_code} (gated or missing); stop")
            with open(out + ".part", "wb") as f:
                for chunk in r.iter_bytes():
                    h.update(chunk)
                    f.write(chunk)
        os.replace(out + ".part", out)
        files[path] = {"sha256": h.hexdigest(), "bytes": os.path.getsize(out), "url": url,
                       "anonymous_http_status": 200}
        print(f"{name}: {path} {files[path]['bytes']} bytes")
    date = subprocess.run(["date", "+%Y-%m-%dT%H:%M:%S%z"], capture_output=True, text=True).stdout.strip()
    src = {"name": name, "url": page_for(s), "repo": s["repo"], "revision": s["rev"],
           "licence": s["licence"], "downloaded": date, "files": files}
    with open(os.path.join(d, "SOURCE.json"), "w") as f:
        json.dump(src, f, indent=1)


def main():
    names = sys.argv[1:] or list(SETS)
    with httpx.Client(timeout=120, headers={"User-Agent": "dataset-fetch/1.0"}) as client:
        for n in names:
            fetch(n, SETS[n], client)


if __name__ == "__main__":
    main()
