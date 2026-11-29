"""Diagnostic only, not part of any team: run ONE stage of a team file on the rows it would get in a
real fight, through the same Otari gateway and referee code, and print the model's raw replies.

Rows are rebuilt at run time from the public generator and a seed (nothing from data/ is stored
here). Columns listed in clean=... are set to their right values first, so the probe isolates this
stage from mistakes made upstream. Junk rows are left out unless the stage is the junk target.

Usage (after `make up`):
  uv run python experiments/probe.py TEAM STAGE SEED [clean=a,b] [batch=N] [prompt=path] [model=M] [repeat=K]
"""
import dataclasses
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from fightnight.cli import _prepare  # noqa: E402
from fightnight.config import Settings  # noqa: E402
from fightnight.corrupt import corrupt, make_golden  # noqa: E402
from fightnight.pipeline import Runner  # noqa: E402
from fightnight.referee import chat_via, load_sample  # noqa: E402
from fightnight.team import load_team  # noqa: E402

team_path, stage_name, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
opts = dict(a.split("=", 1) for a in sys.argv[4:])
s = Settings.load()
team = load_team(Path(team_path))
stage = team.stage(stage_name)
if "batch" in opts:
    stage = dataclasses.replace(stage, batch=int(opts["batch"]))
if "prompt" in opts:
    stage = dataclasses.replace(stage, prompt=Path(opts["prompt"]).resolve())
if "model" in opts:
    stage = dataclasses.replace(stage, **({"models": [opts["model"]] * len(stage.models)} if stage.type == "vote" else {"model": opts["model"]}))

golden = make_golden(s.rows, random.Random(seed))
messy = corrupt(golden, random.Random(seed + 1), s.preset)
right = {g["id"]: g for g in golden}
clean = [c for c in opts.get("clean", "").split(",") if c]
route = next((r for r in team.stages if r.type == "route" and stage_name in r.to.values()), None)
rows = []
for r in messy:
    r = dict(r)
    if r["id"]:
        r.update({c: right[r["id"]][c] for c in clean})
    if route is not None:
        if (route.to.get(str(r.get(route.by, "")).strip()) or route.to.get("*")) != stage_name:
            continue
    elif not r["id"]:
        continue
    rows.append(r)

otari, _, _ = _prepare(s, stage.all_models())
base = chat_via(otari, s.key_team, s.timeout_seconds)


def chat(model, messages, max_tokens):
    res = base(model, messages, max_tokens)
    print(f"\n--- {model}: max_tokens {max_tokens}, {res.seconds:.1f}s, {res.prompt_tokens}+{res.completion_tokens} tokens")
    print("USER:", messages[1]["content"])
    print("REPLY:", res.content)
    return res


print(f"== {stage_name} ({stage.type}, batch {stage.batch}, prompt {stage.prompt.name}) on seed {seed}: {len(rows)} rows, clean={clean}")
for k in range(int(opts.get("repeat", "1"))):
    runner = Runner(team, load_sample(), chat, lambda c: None)
    runner.begin_stage(rows)
    out = runner.run_stage(stage, [dict(r) for r in rows])
    st = runner.stat(stage)
    if len(out) != len(rows):  # a map stage dropped rows (dedup or junk): report ids, not cells
        ids_in = [r["id"] for r in rows]
        ids_out = [r.get("id", "") for r in out]
        left = sorted({i for i in ids_out if i and ids_out.count(i) > 1})
        lost = sorted({i for i in ids_in if i and i not in ids_out})
        print(f"== run {k + 1}: rows in {len(rows)} out {len(out)}, duplicate ids left {left}, ids lost {lost}, "
              f"junk left {ids_out.count('')}, unparsed {st.unparsed}, refused drops {st.refused_drops}, {st.seconds:.0f}s")
        continue
    cols = [stage.column] if stage.type == "vote" else ["date", "vendor", "amount", "category", "note"]
    ok = 0
    for before, after in zip(rows, out if len(out) == len(rows) else [{}] * len(rows)):
        want = right.get(before["id"], {})
        good = all(after.get(c) == want.get(c) for c in cols)
        ok += good
        print(f"  {before['id'] or '(junk)'}: " + "; ".join(f"{c} {before.get(c)!r} -> {after.get(c)!r} (want {want.get(c)!r})" for c in cols) + ("" if good else "   <-- WRONG"))
    kept = len(out)
    print(f"== run {k + 1}: {ok}/{len(rows)} right, unparsed {st.unparsed}, rows in {len(rows)} out {kept}, refused drops {st.refused_drops}, {st.seconds:.0f}s")
