---
name: cp-notes
description: "Puts a competitive programming question into the owner's own CP notes on GitHub, or edits what is already there. Use it whenever they want something saved or changed in their notes: 'add this to my notes', 'put this question in cp notes', 'save this idea', 'note this', 'change / fix / remove this line in Maple tree', 'add this image', 'put it in to do', 'take my inbox', or when they send a photo of handwritten logic, a doubt or accepted code and mention notes. Works from a one line message with typos. To only understand, debug or get hints on a problem, use a breakdown skill instead; if they then say to save it, use this one."
---

# CP notes

The notes are on GitHub, repo `Sushant-Sah1/Competitive-Programming-Notes`, branch **`cp-notes-v2`**. The branch `main` holds the old notes: read them if useful, never change them.

The owner is short on time and doesn't like typing. They send a photo, some code or one rough line, and you do the rest. So don't ask them to recall details or fill a form. Decide from what they sent, and say what you guessed. Ask only if you can't tell which question it is.

## 1. Get the notes and the rules

- **The repo is open (Code tab, Claude Code):** check that you are on the new notes. If there is no `Questions/` folder, you are on `main`, so run `git fetch origin cp-notes-v2` and `git checkout cp-notes-v2`. If you are on another branch made from it, first bring in the newest `origin/cp-notes-v2`.
- **Normal chat:** get a copy to read with `git clone --depth 1 --branch cp-notes-v2 https://github.com/Sushant-Sah1/Competitive-Programming-Notes.git`. If that is not possible, use the shapes at the end of this file and say that you couldn't look at the existing notes.

Then **read `CLAUDE.md` in the repo**. It has the layout, how to write each page, the image rules and the owner's coding style. If it says something different from this file, `CLAUDE.md` wins, as it is the newer one.

Search the notes for the question's id and name before writing. One question has one file, so if it is already there, it is an edit.

## 2. What to do with what they sent

| They send | Do |
|---|---|
| a question with their logic, code, photo or doubt | add it (part 3) |
| only a name or link, nothing done on it yet | one row in `TODO.md`, no hints, because they want to solve it themselves |
| a change to something in the notes | edit it (part 4) |
| "take my inbox" | do part 3 or 4 for each waiting draft in the Drive folder `CP Notes Inbox`. After the push, rename the draft to start with `DONE - ` |

Only add what they sent. No similar questions, extra algorithms or templates of your own: these are their notes, and they add a topic when they reach it. Suggest it in chat if it is really useful.

If the question is from a contest that is still running, stop and say so. It can be added after the contest.

## 3. Add a question

1. **Understand it fully first.** Read the statement, their code and their photo. If a site can't be opened, work from what they sent and say what you couldn't read. Never make up a statement, an editorial, a rating or a verdict.
2. **Check their logic.** If something is wrong, tell them with a small example that breaks it. Don't write a wrong idea as if it is right, and don't silently replace it with yours.
3. **Write `Questions/<id>-<Short-Name>.md`** in the shape below. The Full logic must be complete, so that it can be understood without opening any other page. Use their approach, polished in simple words.
4. **Put it on its topic pages.** For each topic it uses, add an entry in `Topics/<Topic>/<Subtopic>/Questions.md` with only that topic's part of the logic. Use an idea heading which is already there if it fits, else add a new one. Make a new subtopic only if they gave something to write in its `Theory.md`.
5. **Photos:** save it in `images/` and put it right under the step it explains. If you can see the photo but don't have it as a file, don't write an image link, since it would be broken. Tell them under which line to paste it (README shows how to do it on GitHub).
6. **To do:** if it was in `TODO.md`, remove its row.

"What went wrong" and "Keep in mind" only if they said it, or if their failed and accepted code show it. Otherwise leave the section out.

## 4. Edit something

Change only what they asked, and keep everything else on the page as it is. Rough words from them become simple clean lines with the same meaning. If the same fact is also on a topic page, change it there too, so that the pages agree. If they ask to delete a whole question or topic, say what will go and wait for a yes.

## 5. Check and save

If you changed code, compile it with `g++ -std=c++20 -O2 -DONLINE_JUDGE` and run the samples. Compare with a small brute force where practical. If it couldn't be tested, say so in the line above the code.

**When you can push (Code tab, Claude Code)**
1. `python tools/build_index.py`. It rebuilds the lists and must show no errors.
2. The repo is public: look through the diff for emails, account details or anything private.
3. Commit with a short message and push: `git push origin HEAD:cp-notes-v2`. The owner has already approved pushes to this branch for things they send, so don't ask again. Never force push, and never push to `main`.
4. If that push is refused, push your own branch, and give the link to merge it **into `cp-notes-v2`**, not into `main`.

**When you can't push (normal chat)**
Never ask for a GitHub password or token. Instead:
1. Make a draft: the full question file, then "Topic entries" with the page and idea for each one. For an edit: the file, the old lines and the new lines.
2. If Google Drive is connected, save it as one text file in the folder `CP Notes Inbox` (make the folder if it isn't there, and don't share it). Name it like `2285D Reverse Partition`.
3. If not, give the draft in one block that they can copy.
4. Say clearly that it is **not in the notes yet**, and that "take my inbox" in the Code tab or on the laptop puts it in.

## 6. Reply

Short, they may be on the phone: what was added or changed, the link to the page, what you guessed, and anything left for them (like a photo to paste). Page link: `https://github.com/Sushant-Sah1/Competitive-Programming-Notes/blob/cp-notes-v2/Questions/<file>.md`

## Shapes

The question file. The second line must stay in this form, the script reads it. Rating is `-` if there is none. Status is like `solved`, `solved after contest` or `not submitted`.

````markdown
# Reverse Partition
[2285D](https://codeforces.com/problemset/problem/2285/D) | Rating: 1800 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** what this question teaches, in one or two lines.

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
