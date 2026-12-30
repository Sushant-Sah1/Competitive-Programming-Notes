# Trees

Two kinds of tree questions:

**Pass information with DFS**
- Child to parent: sizes, best path down, counts.
- Parent to child: depth, path sums, rerooting.

**Use a property of trees**
- n nodes, n-1 edges, exactly one path between two nodes.
- Group nodes by level when only depth matters.
- Odd and even depth split the tree into two colours.
- Leaf check with an adjacency list: `adj[v].size() == 1` and `v` is not the root.

If the input gives `parent[i] < i`, a simple loop from 2 to n replaces the DFS.

Code: [Templates/Trees](../Templates/Trees.md)

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Maple and Tree Beauty (Easy and Hard)](../Problems/2138C-Maple-and-Tree-Beauty.md) | 1800, 2000 | group nodes by level, only levels up to the nearest leaf matter |
<!-- questions:end -->
