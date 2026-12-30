---
name: cp-notes
description: "Adds anything to the owner's own CP notes on GitHub, or edits what is there: questions, ideas, theory, templates, facts, tricks, mistakes, contest tips, images, to do. Use it whenever they want something saved or changed in their notes: 'add this to my notes', 'put this question in cp notes', 'add this idea', 'add theory of segment tree', 'put my dsu template', 'note this trick', 'new topic', 'fix / remove this line in Maple tree', 'put it in to do', 'take my inbox', or when they send a photo of handwritten notes, a doubt or accepted code and mention notes. Works from a one line message with typos. To only understand, debug or get hints on a problem, use a breakdown skill instead; if they then say to save it, use this one."
---

# CP notes

The notes are on GitHub, repo `Sushant-Sah1/Competitive-Programming-Notes`, branch **`main`**. The branch `old` holds the old notes: read them if useful, never change them.

The owner is short on time and doesn't like typing. They send a photo, some code or one rough line, and you do the rest. So don't ask them to recall details or fill a form. Decide from what they sent, and say what you guessed. Ask only if you can't tell what they are talking about.

**Preview first, always.** The owner decides what goes in their notes. Show what you will add or change, then wait for their ok. Nothing is committed, pushed or saved in Drive before that, not even a small edit or a to do row (part 6).

## 1. Get the notes and the rules

- **The repo is open (Code tab, Claude Code):** check that you are on the new notes. If there is no `Questions/` folder, you are on the old notes, so run `git fetch origin main` and `git checkout main`. If you are on another branch made from it, first bring in the newest `origin/main`.
- **Normal chat:** get a copy to read with `git clone --depth 1 --branch main https://github.com/Sushant-Sah1/Competitive-Programming-Notes.git`. If that is not possible, use the shapes at the end of this file and say that you couldn't look at the existing notes.

Then **read `CLAUDE.md` in the repo**. It has the layout, how to write each page, the image rules and the owner's coding style. If it says something different from this file, `CLAUDE.md` wins, as it is the newer one.

Search the notes before writing: the question's id and name, or the words of the idea or topic. Each question, idea and template lives in one place, so if it is already there, improve that place and don't write it twice.

## 2. What to do with what they sent

| They send | Do |
|---|---|
| a question with their logic, code, photo or doubt | add it (part 3) |
| an idea, trick or observation | under its topic, in `Questions.md` (part 4) |
| theory, a fact, a proof, a template or snippet | in the `Theory.md` of its topic (part 4) |
| a new topic | its own folder (part 4) |
| a mistake they made, or a contest or debugging tip | the "What went wrong" of that question, or `Contest-Page.md` if it is general |
| only a name or link, nothing done on it yet | one row in `TODO.md`, no hints, because they want to solve it themselves |
| a change to something in the notes | edit it (part 5) |
| a rule for the future, like "always do this" or "never write that" | add it to `CLAUDE.md` in the section where it fits, in one line, after the preview. A new chat remembers only what is in the repo. If it goes against an older rule, replace that one and say so |
| "take my inbox" | do part 3, 4 or 5 for each waiting draft in the Drive folder `CP Notes Inbox`. After the push, rename the draft to start with `DONE - ` |

One message can have many of these, like a question with a new trick and a template. Put each part in its own place and link them.

Add what they sent or asked for, and nothing more. No similar questions, extra algorithms or side topics of your own: these are their notes, and they add a topic when they reach it. Suggest it in chat if it is really useful.

If the question is from a contest that is still running, stop and say so. It can be added after the contest.

## 3. Add a question

1. **Understand it fully first.** Read the statement, their code and their photo. If a site can't be opened, work from what they sent and say what you couldn't read. Never make up a statement, an editorial, a rating or a verdict.
2. **Check their logic.** If something is wrong, tell them with a small example that breaks it. Don't write a wrong idea as if it is right, and don't silently replace it with yours.
3. **Write `Questions/<id>-<Short-Name>.md`** in the shape below. The Full logic must be complete, so that it can be understood without opening any other page. Use their approach, polished in simple words.
4. **Put it on its topic pages.** For each topic it uses, add an entry in `Topics/<Topic>/<Subtopic>/Questions.md` with only that topic's part of the logic. Use an idea heading which is already there if it fits, else add a new one. Make a new subtopic only if they gave something to write in its `Theory.md`.
5. **Photos:** put the image right under the step it explains, saved in `images/`. Redraw rough sketches as clean diagrams with real numbers. The original photo is not needed then. If a photo is kept as it is, follow the rest of this step. If you can see the photo but don't have it as a file, don't write an image link, since it would be broken. Tell them under which line to paste it (README shows how to do it on GitHub).
6. **To do:** if it was in `TODO.md`, remove its row.

"What went wrong" and "Keep in mind" only if they said it, or if their failed and accepted code show it. Otherwise leave the section out. What went wrong is kept only if the lesson helps in other questions too.

## 4. Add an idea, theory or template

**Where:** pick the topic by what the idea is really about, not by the question it came from. If two topics fit, write it in the main one and link it from the other. Tell them where you put it.

**An idea** goes in `Topics/<Topic>/<Subtopic>/Questions.md` as `## idea name`, then `**Idea:**` with one or two lines on what it is and when it works. Name it by what it says ("OR never makes a number smaller"), so it can be found in `Ideas.md`. If it came from a question in the notes, add that question under it. Without any question it is fine too, the index shows "no question yet".

**Theory** goes in `Theory.md`. Write it from zero, for someone who knows nothing about it: what it is, how to think of it, why it works, a small example with real numbers, what to look for. Look at `Topics/DP/Bitset/Theory.md` for how full it should be. A single fact or proof is only a small section on the page which is already there, not a page of its own. Template, Keep in mind and What to look for are general and basic. Only what is very specific to one question goes in that question's file.

**A template** goes inside `Theory.md`, never in a separate folder: the clean code with its TC, how to use it, and a small use case with input and result. Start from their code. Compile it and compare it with a brute force. If there is already a template for the same thing, improve that one and don't keep two.

**They only name a topic** ("add theory of segment tree") and send nothing: asking for it is enough, so write it. Use what they have first: the old notes on the branch `old`, and on the laptop anything in `C:\dev\cp` (also `DSA`). If they have no code for it, write the plain standard version in their style, only the basic one, and say in the reply that it is not from their code.

**A new topic** is a folder `Topics/<Topic>/<Subtopic>/` with `Theory.md`, and `Questions.md` once there is an idea or question. Add the folder name to `ORDER` (and a new big topic to `TOPICS`) in `tools/build_index.py` at the place where it should be read. First check that it isn't just a section of a topic which is there.

## 5. Edit something

Change only what they asked, and keep everything else on the page as it is. Rough words from them become simple clean lines with the same meaning. If the same fact is also on a topic page, change it there too, so that the pages agree. If they ask to delete a whole question or topic, say what will go and wait for a yes.

## 6. Check and save

If you changed code, compile it with `g++ -std=c++20 -O2 -DONLINE_JUDGE` and run the samples. Compare with a small brute force where practical. If it couldn't be tested, say so in the line above the code.

**Preview**
1. Test the code first, so that the preview is the final version.
2. Show everything from their message in one preview, not one question per file:
    - new text: the finished text as it will be on the page, with the page and heading where it goes. Long code can be left out if it is theirs and unchanged, just say so
    - an edit: the old lines and the new lines
    - what you guessed, and anything which you added that they didn't send
3. End with one short question: ok to add this?
4. If they change something, show the changed part again. If they ok only some parts, add only those.
5. The ok is only for what was shown. If something else has to change later, preview that too. The lists which the script makes don't need a preview.

**After their ok, when you can push (Code tab, Claude Code)**
1. `python tools/build_index.py`. It rebuilds the lists and must show no errors.
2. The repo is public: look through the diff for emails, account details or anything private.
3. Commit with a short message and push: `git push origin HEAD:main`. Never force push, and never push to `old`.
4. If that push is refused, push your own branch, and give the link to merge it into `main`.

**After their ok, when you can't push (normal chat)**
Never ask for a GitHub password or token. Instead:
1. Make a draft of the finished text, with the page and heading where each part goes. For a question that is the full question file, then its topic entries. For an edit: the page, the old lines and the new lines.
2. If Google Drive is connected, save it as one text file in the folder `CP Notes Inbox` (make the folder if it isn't there, and don't share it). Name it by what it is, like `2285D Reverse Partition` or `Theory - Segment Tree`.
3. If not, give the draft in one block that they can copy.
4. Say clearly that it is **not in the notes yet**, and that "take my inbox" in the Code tab or on the laptop puts it in.

## 7. Reply

Short, they may be on the phone: what was added or changed, the link to the page, what you guessed, and anything left for them (like a photo to paste). Page link: `https://github.com/Sushant-Sah1/Competitive-Programming-Notes/blob/main/<path of the page>`

## Shapes

The question file. The second line must stay in this form, the script reads it. The script fills the "Used in" list between the two `used` lines, so keep them under the main box. Rating is `-` if there is none. Status is like `solved`, `solved after contest` or `not submitted`.

````markdown
# Reverse Partition
[2285D](https://codeforces.com/problemset/problem/2285/D) | Rating: 1800 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** what this question teaches, in one or two lines.

<!-- used:start -->
<!-- used:end -->

## Statement
Simple words, with constraints.

## How to identify
- only if there is something real to say

## Full logic
1. The complete solution in steps, all topics joined.

## What went wrong
Only if real.

## Editorial
[Tutorial](link): same idea, or what is different, in own words.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
```
</details>
````

An entry on a topic page. The `###` line must be the same as the title in the question file.

```markdown
## Find the allowed cut places
**Idea:** one or two lines on the idea itself.

### Reverse Partition
- only the part of the logic which belongs to this topic

[Open the question](../../../Questions/2285D-Reverse-Partition.md)
```

A theory page. Leave out any heading which has nothing to say. The script adds the list of ideas at the end by itself. The first link is only for when `Questions.md` exists.

```markdown
# Topic Name

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
From zero, in simple words.

## How to think
The main idea, with an image if they gave one.

## Template
TC = O(...). The code, then **Use case:** with real numbers and the result.

## Keep in mind
## What to look for
```
