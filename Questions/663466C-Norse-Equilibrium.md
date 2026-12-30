# The Norse Equilibrium
[Gym 663466 C](https://codeforces.com/gym/663466/problem/C) | Rating: - | Status: only the idea, no code saved

> [!IMPORTANT]
> **Main object:** write the condition of an edge as an equation. Most of it cancels, and only "subtree size = total ones" is left.

<!-- used:start -->
**Used in**
- [Trees / Tree Observations and Construction](../Topics/Trees/Observation/Questions.md#an-edge-cuts-the-tree-in-two): An edge cuts the tree in two
<!-- used:end -->

## Statement
(From your notes, the page can't be opened anymore.) Each node of a tree has 0, 1 or ?. An edge is in equilibrium if the zeros on one side are as many as the ones on the other side. Replace each ? to get the most such edges.

## Full logic
1. Take one way of filling the ?. Say there are x ones in total.
2. An edge cuts off a subtree with s nodes. Let it have y ones, so s-y zeros. The rest of the tree has x-y ones.
3. The condition: zeros of the subtree = ones of the rest: s-y=x-y, so **s=x**. y cancels out!
4. So it doesn't matter where the ones are, only how many there are in total.
5. cnt[s] = number of subtrees with size s, from one dfs.
6. With c ones fixed and q question marks, x can be anything from c to c+q. The answer is the max of cnt[x] in this range.

**Example:** the line 1-2-3-4 with root 1 has subtrees of sizes 3, 2, 1. If x can be 2 or 3, the answer is 1.

It is like the coin puzzle: with x heads on the table, take any x coins and flip them, both groups have the same number of heads.
