"""Rebuilds the question tables in README.md and Topics/*.md from the headers in Problems/*.md.
Run from the repo folder: python tools/build_index.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- questions:start -->", "<!-- questions:end -->"
problems, topics, errors = [], {}, []

for f in sorted((ROOT / "Problems").glob("*.md")):
    t = f.read_text(encoding="utf-8")
    head = re.search(r"^(.*) \| Rating: (.*?) \| Status: (.*?) \| (.*)$", t, re.M)
    if not head:
        errors.append(f"{f.name}: bad header line")
        continue
    uses = re.findall(r"^- \[([^\]]+)\]\(\.\./Topics/([^)]+)\.md\): (.*)$", t, re.M)
    p = dict(title=t.splitlines()[0][2:], file=f.name, rating=head[2], status=head[3], uses=uses)
    problems.append(p)
    for name, page, line in uses:
        topics.setdefault(page, []).append((p, line))

def put(path, table):
    t = path.read_text(encoding="utf-8")
    if START not in t:
        t = t.rstrip() + f"\n\n## Questions\n{START}\n{END}\n"
    a, b = t.index(START) + len(START), t.index(END)
    path.write_text(t[:a] + "\n" + table + "\n" + t[b:], encoding="utf-8", newline="\n")

key = lambda p: (p["rating"], p["title"])
for page in sorted((ROOT / "Topics").glob("*.md")):
    rows = sorted(topics.pop(page.stem, []), key=lambda r: key(r[0]))
    table = "| Question | Rating | How it is used there |\n|---|---|---|\n" + "\n".join(
        f"| [{p['title']}](../Problems/{p['file']}) | {p['rating']} | {line} |" for p, line in rows)
    put(page, table if rows else "None yet.")
errors += [f"missing page Topics/{x}.md" for x in topics]

put(ROOT / "README.md", "| Question | Rating | Status | Topics |\n|---|---|---|---|\n" + "\n".join(
    f"| [{p['title']}](Problems/{p['file']}) | {p['rating']} | {p['status']} | "
    + ", ".join(f"[{n}](Topics/{pg}.md)" for n, pg, _ in p["uses"]) + " |"
    for p in sorted(problems, key=key)))

for f in ROOT.rglob("*.md"):        # every local link and image must exist
    for link in re.findall(r"\]\(([^)#]+)\)", re.sub(r"```.*?```", "", f.read_text(encoding="utf-8"), flags=re.S)):
        if "://" not in link and not (f.parent / link).exists():
            errors.append(f"{f.relative_to(ROOT)}: broken link {link}")
print(f"{len(problems)} questions", *errors, sep="\n")
raise SystemExit(bool(errors))
