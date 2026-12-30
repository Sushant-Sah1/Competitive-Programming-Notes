# Rerooting

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
One dfs gives the answer for the root only. When the answer is needed for **every** node as the root, running a dfs from each is O(n^2). Rerooting does it with 2 dfs, O(n).

## How to think
From any node, the tree has two parts: what is below it (children), and what is above it (through the parent).
1. **First dfs:** find the value coming from below, for each node.
2. **Second dfs:** go from the root down, and give each child the value of "everything above it".
3. For a child i, everything above it = the parent's full value **without the part of i**.
4. Answer of a node = own + below + above.

    ![below i and above i](../../../images/rerooting.png)

**Use case:** sum of the distances to all the other nodes, in the line 1-2-3 with root 1.
- first dfs: below 3 is 0 (size 1), below 2 is 1 (size 2), below 1 is 3 (size 3). The answer of 1 is 3.
- going from 1 to 2: the 2 nodes in the subtree of 2 get closer by 1, the other 1 gets farther by 1. So 3-2+1 = 2.
- going from 2 to 3: 2-1+2 = 3.

## What to look for
- "for each node, find the best/sum/count over the whole tree"
- easy to solve if the root was fixed

## Keep in mind
- remove the child's own part before sending the value down. Otherwise it is counted twice.
- if the joining is max and not sum, the child's part can't be subtracted. Keep the best and the second best.

## Ideas and their questions
<!-- ideas:start -->
- [Remove the child's part, send the rest down](Questions.md#remove-the-childs-part-send-the-rest-down): Maximum White Subtree
<!-- ideas:end -->
