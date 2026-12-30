# DP on Graphs and Trees: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Best value at each node](#best-value-at-each-node): Fewer Batteries
- [Join the children](#join-the-children): Cherry Tree, Tree Colorings
<!-- ideas:end -->

## Best value at each node
**Idea:** if having more is always better, keep only the best value for each node and not all the paths.

### Fewer Batteries
- dp[v] = max batteries at v within the limit, edges go from small to big

[Open the question](../../../Questions/2110D-Fewer-Batteries.md)

## Join the children
**Idea:** the dp of a node comes from the dp of its children.

### Cherry Tree
- knapsack over the children with the count mod 3

[Open the question](../../../Questions/2184F-Cherry-Tree.md)

### Tree Colorings
- the ways of the children multiply

[Open the question](../../../Questions/2112E-Tree-Colorings.md)
