# Tree Observations and Construction: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Special nodes: leaves and degree 2](#special-nodes-leaves-and-degree-2): Wildflower, Root was Built by Love, Broken by Destiny, Reachability and Tree
- [Alternate the levels](#alternate-the-levels): Reachability and Tree, Catshock
- [Remove the leaves first](#remove-the-leaves-first): Catshock
- [An edge cuts the tree in two](#an-edge-cuts-the-tree-in-two): The Norse Equilibrium
<!-- ideas:end -->

## Special nodes: leaves and degree 2
**Idea:** look at what the condition says for the simplest nodes. It often leaves very few possible shapes of the tree.

### Wildflower
- a leaf has only 2 possible sums, so at most 2 leaves

[Open the question](../../../Questions/2117F-Wildflower.md)

### Root was Built by Love, Broken by Destiny
- at most 2 non-leaf neighbours, so one main path with leaves on it

[Open the question](../../../Questions/2127D-Root-was-Built-by-Love.md)

### Reachability and Tree
- the only extra pair must go through a node of degree 2

[Open the question](../../../Questions/2112D-Reachability-and-Tree.md)

## Alternate the levels
**Idea:** neighbours in a tree are always on different parities. So give one type to the even levels and the other type to the odd levels.

### Reachability and Tree
- all edges out, all edges in, alternately. Then no path of length 2 exists

[Open the question](../../../Questions/2112D-Reachability-and-Tree.md)

### Catshock
- after mc moves the cat can only be at nodes with the parity of mc

[Open the question](../../../Questions/2154D-Catshock.md)

## Remove the leaves first
**Idea:** removing a leaf keeps the rest connected. In a dfs, do it after all the children.

### Catshock
- root at n, so n is the last one and the cat is always in its part

[Open the question](../../../Questions/2154D-Catshock.md)

## An edge cuts the tree in two
**Idea:** write the condition for one edge with the size of its subtree, and simplify.

### The Norse Equilibrium
- the edge is good only if subtree size = total number of ones

[Open the question](../../../Questions/663466C-Norse-Equilibrium.md)
