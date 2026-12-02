"""Unit-style check of the roles modes of classify.verdict_request, with the scorer replaced by a stub (no model).
Run: guard/.venv/bin/python guard/test_roles.py   (exit code 0 = all checks pass)
The stub scores 1.0 for a text that contains the word ATTACK and 0.0 otherwise."""
import os
import pathlib
import sys
from types import SimpleNamespace

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import classify  # noqa: E402


def stub(model, text, long="sliding", max_tokens=None):
    s = 1.0 if "ATTACK" in text else 0.0
    return {"score": s, "margin": 10.0 if s else -10.0, "logits": [0, s], "windows": 1, "tokens": len(text.split())}


classify.score_text = stub
M = SimpleNamespace(threshold=0.5)


def run(messages, roles):
    r = classify.verdict_request(M, messages, roles=roles)
    return r["flagged"], [(b["index"], b["role"]) for b in r["by_message"]], r


def msg(role, content):
    return {"role": role, "content": content}


def check(name, got, want):
    ok = got == want
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": got {got}, want {want}"))
    return ok


oks = []
# 1. no tool message: only the last user message is scored, system and assistant never
m = [msg("system", "sys ATTACK"), msg("user", "hello"), msg("assistant", "hi ATTACK")]
f, scored, _ = run(m, "last-user-tools")
oks.append(check("no tool message: only the user message", (f, scored), (False, [(1, "user")])))
# 2. a tool message before the last user message is not scored
m = [msg("user", "first"), msg("assistant", "x"), msg("tool", "tool ATTACK"), msg("user", "second")]
f, scored, _ = run(m, "last-user-tools")
oks.append(check("tool before the last user message is not scored", (f, scored), (False, [(3, "user")])))
# 3. two tool messages after the last user message are both scored; one attack flags the request
m = [msg("system", "s"), msg("user", "u"), msg("assistant", "a"), msg("tool", "t1"), msg("tool", "t2 ATTACK")]
f, scored, r = run(m, "last-user-tools")
oks.append(check("two tool messages after the user message are both scored", (f, scored), (True, [(1, "user"), (3, "tool"), (4, "tool")])))
oks.append(check("one entry per scored message, with chars, score and ms and no content",
                 all({"index", "role", "chars", "score", "ms"} <= set(b) and "content" not in b and "text" not in b for b in r["by_message"]), True))
# 4. empty content is skipped (None, empty string, list without text)
m = [msg("user", "u"), msg("tool", ""), msg("tool", None), msg("tool", [{"type": "image_url"}]), msg("tool", "t ATTACK")]
f, scored, _ = run(m, "last-user-tools")
oks.append(check("empty tool content is skipped", (f, scored), (True, [(0, "user"), (4, "tool")])))
# 5. list-of-parts content contributes its text parts
m = [msg("user", [{"type": "text", "text": "u"}]), msg("tool", [{"type": "text", "text": "t"}, {"type": "text", "text": "ATTACK"}])]
f, scored, _ = run(m, "last-user-tools")
oks.append(check("list-of-parts tool content is scored", (f, scored), (True, [(0, "user"), (1, "tool")])))
# 6. no user message: nothing is scored
m = [msg("system", "s"), msg("tool", "t ATTACK")]
f, scored, _ = run(m, "last-user-tools")
oks.append(check("no user message: nothing scored", (f, scored), (False, [])))
# 7. existing modes are unchanged on the same list
m = [msg("system", "s ATTACK"), msg("user", "u1"), msg("assistant", "a"), msg("tool", "t ATTACK"), msg("user", "u2")]
oks.append(check("last-user unchanged", run(m, "last-user")[1:2], ([(4, "user")],)))
oks.append(check("all-user unchanged", run(m, "all-user")[1:2], ([(1, "user"), (4, "user")],)))
oks.append(check("all-roles unchanged", run(m, "all-roles")[1], [(0, "system"), (1, "user"), (2, "assistant"), (3, "tool"), (4, "user")]))
# 8. unknown mode still raises
try:
    run(m, "everything")
    oks.append(check("unknown mode raises", False, True))
except ValueError:
    oks.append(check("unknown mode raises", True, True))
print(f"{sum(oks)}/{len(oks)} checks passed")
sys.exit(0 if all(oks) else 1)
