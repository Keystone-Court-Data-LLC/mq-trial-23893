"""Replay of tests_v2/db_migrations/test_alembic_chain_complete.py::test_every_parent_exists_one_head_one_base: fails when two
revisions share a parent (a fork). Synthetic files only."""
import os, re, sys
vdir = "db/revisions/core/versions"
rx = re.compile(r"""^(revision|down_revision)\s*=\s*(None|["']([^"']+)["'])""", re.M)
revs = {}
for n in sorted(os.listdir(vdir)):
    if n.endswith(".py"):
        f = {m.group(1): m.group(3) for m in rx.finditer(open(os.path.join(vdir, n)).read())}
        revs[f["revision"]] = f.get("down_revision")
parents = [d for d in revs.values() if d]
if len(parents) != len(set(parents)):
    print("core: two revisions share a parent (fork): another PR took the head first"); sys.exit(1)
print("one head ok:", [r for r in revs if r not in parents])
