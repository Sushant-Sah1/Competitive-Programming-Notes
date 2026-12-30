"""Rebuilds every generated list. Run from the repo folder: python tools/build_index.py

You write:   Questions/X.md and Topics/<Topic>/<Subtopic>/Theory.md + Questions.md
It makes:    Ideas.md, the lists in README.md, the idea list on each topic page,
             and the "Used in" list at the top of each question
A subtopic without questions can have only Theory.md."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []
# reading order, anything not listed comes after these
TOPICS = ["Bitwise", "Maths", "Geometry", "Greedy", "Binary-Search", "Stack-and-Set", "Subarrays", "DP", "Trees", "Graphs", "Games",
          "Problem-Solving"]
ORDER = ["Basics", "OR", "XOR", "XOR-0-to-n", "Bitmasking",
         "Modulo", "Binpow", "GCD", "Primes-and-Factors", "Combinatorics", "Expectation", "Expression", "Precision",
         "Greedy", "Constructive", "Stack", "Set", "Ordered-Set", "Inversion-Count", "Intervals",
         "Knapsack", "Subset-Sum", "Counting", "Bitset", "LIS", "LCS", "Matching", "Grid", "Stocks", "Previous-Info",
         "Intro", "DFS", "BFS", "Diameter", "LCA", "Rerooting", "Observation",
         "Connected-Components", "Cycle-Detection", "Bipartite", "Topological-Sort", "Dijkstra", "Bellman-Ford", "Floyd-Warshall",
         "DSU", "MST", "SCC", "Bridges", "Articulation-Points", "DP-on-Graphs", "Paths", "Revision",
         "Techniques", "Change-of-Representation", "Partition", "Pruning", "Divide-and-Conquer"]
place = lambda n, order: (order.index(n) if n in order else len(order), n)
read = lambda f: f.read_text(encoding="utf-8")
write = lambda f, t: f.write_text(t, encoding="utf-8", newline="\n")
slug = lambda s: re.sub(r"[^\w\- ]", "", s.lower()).replace(" ", "-")   # how GitHub makes heading links

def put(path, name, body, heading=""):
    """Replace the text between <!-- name:start --> and <!-- name:end -->."""
    t, a, b = read(path), f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if a not in t:
        t = t.rstrip() + f"\n\n{heading}\n{a}\n{b}\n"
    i, j = t.index(a) + len(a), t.index(b)
    write(path, t[:i] + "\n" + body + "\n" + t[j:])

# questions
questions = {}
for f in sorted((ROOT / "Questions").glob("*.md")):
    t = read(f)
    head = re.search(r"^(.*) \| Rating: (.*?) \| Status: (.*?)( \| .*)?$", t, re.M)
    if not head:
        errors.append(f"{f.name}: bad line under the title")
        continue
    questions[f.name] = dict(title=t.splitlines()[0][2:], rating=head[2], status=head[3], used=[])

# topic / subtopic / idea
topics = {}
for theory in sorted((ROOT / "Topics").glob("*/*/Theory.md"),
                     key=lambda p: (place(p.parts[-3], TOPICS), place(p.parts[-2], ORDER))):
    topic, folder, page = theory.parts[-3].replace("-", " "), theory.parts[-2], theory.with_name("Questions.md")
    sub = dict(name=read(theory).splitlines()[0][2:], path=f"Topics/{theory.parts[-3]}/{folder}", ideas=[])
    topics.setdefault(topic, []).append(sub)
    if not page.exists():
        continue
    for part in re.split(r"^## ", read(page), flags=re.M)[1:]:
        idea, found = part.splitlines()[0].strip(), []
        if "**Idea:**" not in part:
            errors.append(f"{sub['path']}: no **Idea:** line under '{idea}'")
        for block in re.split(r"^### ", part, flags=re.M)[1:]:
            title = block.splitlines()[0].strip()
            link = re.search(r"\[Open the question\]\(\.\./\.\./\.\./Questions/([^)]+)\)", block)
            if not link or link[1] not in questions:
                errors.append(f"{sub['path']}: '{title}' has no working question link")
                continue
            if questions[link[1]]["title"] != title:
                errors.append(f"{sub['path']}: '{title}' is called '{questions[link[1]]['title']}' in its file")
            questions[link[1]]["used"].append((topic, sub, idea))
            found.append((title, link[1]))
        sub["ideas"].append((idea, found))

names = lambda found: ", ".join(t for t, _ in found) or "no question yet"
ideas_page = ["# Find an idea", "", "Every idea and the questions which use it. Search this page with a word (xor, limit, remainder...).", "",
              "[Home](README.md)"]
home = []
for topic, subs in topics.items():
    ideas_page += ["", f"## {topic}"]
    home += ["", f"### {topic}"]
    for s in subs:
        if not s["ideas"]:
            home.append(f"- **{s['name']}**: [Theory]({s['path']}/Theory.md)")
            continue
        line = lambda base: "\n".join(f"- [{i}]({base}#{slug(i)}): {names(q)}" for i, q in s["ideas"])
        put(ROOT / s["path"] / "Questions.md", "ideas", line(""))
        put(ROOT / s["path"] / "Theory.md", "ideas", line("Questions.md"), "## Ideas and their questions")
        ideas_page += ["", f"**{s['name']}** ([Theory]({s['path']}/Theory.md))", "", line(f"{s['path']}/Questions.md")]
        count = len({f for _, q in s["ideas"] for _, f in q})
        home.append(f"- **{s['name']}**: [Theory]({s['path']}/Theory.md) | [Questions]({s['path']}/Questions.md) ({count})")
write(ROOT / "Ideas.md", "\n".join(ideas_page) + "\n")
put(ROOT / "README.md", "topics", "\n".join(home).strip())

for f, q in questions.items():
    if q["used"]:
        put(ROOT / "Questions" / f, "used", "**Used in**\n" + "\n".join(
            f"- [{t} / {s['name']}](../{s['path']}/Questions.md#{slug(i)}): {i}" for t, s, i in q["used"]))
    else:
        errors.append(f"{f}: not on any topic page")

key = lambda f: (questions[f]["rating"] == "-", questions[f]["rating"], questions[f]["title"])
rows = []
for f in sorted(questions, key=key):
    q = questions[f]
    where = [f"[{s['name']}]({s['path']}/Questions.md)" for _, s, _ in q["used"]]
    todo = " (not submitted)" if "submit" in q["status"] else ""
    rows.append(f"| [{q['title']}](Questions/{f}){todo} | {q['rating']} | {', '.join(dict.fromkeys(where))} |")
put(ROOT / "README.md", "questions", "| Question | Rating | Topics |\n|---|---|---|\n" + "\n".join(rows))

errors += [f"{p.parent.relative_to(ROOT).as_posix()}: no Theory.md" for p in ROOT.glob("Topics/*/*/Questions.md")
           if not p.with_name("Theory.md").exists()]

for f in ROOT.rglob("*.md"):                             # every link, heading link and image must exist
    for link in re.findall(r"\]\(([^)]+)\)", re.sub(r"```.*?```|`[^`\n]+`", "", read(f), flags=re.S)):
        if "://" in link:
            continue
        path, _, anchor = link.partition("#")
        target = f.parent / path if path else f
        if not target.exists():
            errors.append(f"{f.relative_to(ROOT)}: broken link {link}")
        elif anchor and anchor not in [slug(h) for h in re.findall(r"^#+ (.+)$", read(target), re.M)]:
            errors.append(f"{f.relative_to(ROOT)}: no heading for {link}")
print(f"{len(questions)} questions, {sum(len(s['ideas']) for x in topics.values() for s in x)} ideas", *errors, sep="\n")
raise SystemExit(bool(errors))
