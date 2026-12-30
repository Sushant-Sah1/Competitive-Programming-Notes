# Paths and Interactive Graphs

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Questions about the list of all the paths, or where the graph is hidden and we ask for it.

## How to think
- **Number of paths from v:** cnt[v] = 1 + sum of cnt[u] for each edge v→u (1 for v alone). It works if there is no cycle.
- **Sorted list of paths:** all the paths which start with the same part are together. So the ones which continue a path come just after it.
- **Interactive:** what is already known? Don't ask anything whose answer gives nothing new. The limit on the questions (like n+m) is a hint: one question for each node and each edge.

**Use case:** 1→2, 1→3, 2→3. cnt[3]=1, cnt[2]=1+1=2, cnt[1]=1+2+1=4. Total 7 paths.

![number of paths from each node](../../../images/paths-count.png)

## Keep in mind
- `endl` after each question, it also flushes the output

## Ideas and their questions
<!-- ideas:start -->
- [Skip what is already known](Questions.md#skip-what-is-already-known): Interactive Graph (Hard)
<!-- ideas:end -->
