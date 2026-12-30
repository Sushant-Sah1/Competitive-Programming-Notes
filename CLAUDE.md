# How these notes work

Competitive programming notes and question bank. Work on the branch `main`. The old notes are on the branch `old`: read them, don't change them.

When the owner sends a question, idea, theory, template or change, follow the skill `.claude/skills/cp-notes/SKILL.md`. A copy of it is saved in their Claude account for normal chats, so after changing it here, save it there again too.

## Layout
```
Ideas.md                      every idea with its questions (made by the script)
Topics/<Topic>/<Subtopic>/
    Theory.md                 full tutorial: from zero, template, use case, what to look for
    Questions.md              question bank, grouped by idea
Questions/                    exactly one file per question, easy and hard versions together
images/                       named by question or topic, like 2285D-1.png
```
- Templates go inside Theory.md, there is no separate folder for them. General tips and the base file are in `Contest-Page.md`.
- General basics of a big topic (words, types, input, how to store) go in its own first page, `Intro` or `Basics`, and not inside a standalone one like DFS.
- A standalone idea (like XOR from 0 to n) is a subtopic of its own.
- A subtopic with a template but no question yet has only Theory.md (like Trees/Diameter).
- `TODO.md`: questions from the old notes where nothing is done yet, no hints or spoilers.

## Writing Theory.md
Copy the shape of `Topics/DP/Bitset/Theory.md`. Write it for someone who knows nothing about it.
- what it is, how to think of it, clean template, **a small use case with real numbers and the result**, keep in mind, what to look for.
- Not every topic needs all of these. Leave out what has nothing to say.
- Template, Keep in mind and What to look for are general and basic. Only what is very specific to one question goes in that question's file.
- If the owner has nothing on a subtopic, don't make the page. They add it when they reach it. Asking for it ("add theory of ...") counts as reaching it.

## Writing Questions.md
Copy the shape of `Topics/DP/Subset-Sum/Questions.md`.
- `## idea name`, then `**Idea:**` with a small definition
- `### question name` (same as the title in its file), then only the logic for this subtopic, then `[Open the question](...)`
- A question with many topics gets an entry in each of them, each with only its own part.

## Writing a question
Copy the shape of `Questions/2138C-Maple-and-Tree-Beauty.md`. The script reads the line under the title and fills the "Used in" list.
1. **Main object** in the box: what this question teaches or wants you to remember
2. Statement in simple words, with constraints
3. How to identify, what went wrong: only when there is something real to say
4. **Full logic**: the complete solution in steps with all the topics joined together, so it can be understood without opening any other page. Proof, small example and images where they help.
5. Editorial in your own words with a link, never copied
6. Code inside `<details>`
- "What went wrong" comes from the old notes or from comparing failed and accepted submissions. Never invent it.
- What went wrong is kept only if the lesson helps in other questions too.
- Simple words, short lines.

## Images
- Put an image **right under the step or line it explains**, in Theory, Questions or a question file. Never collect them at the end of the page.
- Save it in `images/`, named by question or topic (`2285D-cut.jpg`, `dsu.png`). From `Questions/` the link is `![text](../images/name.png)`, from a topic page `![text](../../../images/name.png)`. Inside a numbered step, indent it by 4 spaces so the numbers go on.
- Redraw rough sketches as clean diagrams with real numbers. The original photo is not needed then.
- The owner's own drawing comes first. If a photo is kept and has many steps, cut it into parts, put each part at its step, and keep a link to the full page.
- If there is no drawing and a picture really helps, draw a simple one with the same numbers as the example on the page.
- No images from editorials, videos or other sites.

## Only the owner's own work
- The owner gives the content, you polish it. Anything in their cp folder can be used, including DSA. Don't add topics, algorithms or templates that are nowhere in their notes or code, unless they ask for that one. Otherwise suggest it in chat.
- **Only questions which are in the old cpnotes.** Don't add any other question until the owner asks for it, not even solved ones or ones from DSA. Sending a question to put in the notes counts as asking, for that one question. If nothing is done on a question yet, it goes in `TODO.md`.
- Explaining their own template properly is fine. Adding a new one is only for when they ask for it.
- Start from their accepted code. Remove debug prints and unused lines, and keep their logic and names. If something must change, say what in the note.

## Their coding style
- `using ll=long long;`, solution in `void f()`, tests with `for(int i=0;i<k;i++){ f(); }`
- input: `ll x;cin>>x;` then `a.push_back(x);`
- loops: `for(int i=0;i<n;i++){` and `for(auto i:a){`, no space after for/if, always braces, `}else{`
- output with `endl`. Names like `ans`, `indx`, `maxi`, `mp`, `st`, `pq`, `cur`, `par`, `adj`
- plain functions with everything passed by reference. No lambdas, ternaries, size_t or while(t--)
- only one binpow, `binpow(a,b,m)`, from `Topics/Maths/Binpow/Theory.md`. nCr is written with `fact` and binpow

## Before each commit
**Preview first, always.** Show the owner the exact text you will add or change and where it goes, and wait for their ok. This is for everything, also small edits. One preview for the whole message.

1. Compile the code, run the samples, and compare with a brute force where practical. Say in the note if the code was not submitted.
2. Run `python tools/build_index.py`. It rebuilds the lists and finds broken links.
3. New subtopic: add its folder name to `ORDER` in the script if the reading order matters.

This repo is public: no emails, account details or other private information.
