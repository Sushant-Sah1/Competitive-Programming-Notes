# How these notes work

Competitive programming notes and question bank. Work on the branch `cp-notes-v2`. The old notes are on `main`: read them, don't change them.

## Layout
- `Problems/`: exactly one file per question. Easy and hard versions share a file.
- `Topics/`: one page per topic or way of thinking. Short theory, then a question table made by the script. Never copy a question here.
- `Templates/`: tested code. `images/`: named by question, like `2285D-1.png`.
- `TODO.md`: questions left to write. `BACKLOG.md`: unsolved questions, no hints or spoilers.

## Writing a question
Copy the shape of `Problems/2285D-Reverse-Partition.md`. The script reads the line under the title and the **Topics** list, so keep their format.
- Always: problem in about 2 lines, logic flow, code inside `<details>`.
- Only when there is something real to say: what went wrong, keep in mind, key idea, editorial. Otherwise leave the section out.
- "What went wrong" comes from the old notes or from comparing failed and accepted submissions. Never invent it. Say so when something is a guess.
- Read the statement and the tutorial. Explain the tutorial in your own words with a link, and never copy it.
- Use the owner's own photos and drawings where they help.
- Simple words, short lines.

## Before each commit
1. Compile the code, run the samples, and compare with a brute force where practical. Say in the note if the code was not submitted.
2. Run `python tools/build_index.py`. It rebuilds the tables and finds broken links.
3. New topic page: add it to the README topic table.

This repo is public: no emails, account details or other private information.
