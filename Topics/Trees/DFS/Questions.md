# Tree DFS: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Return only what the parent needs](#return-only-what-the-parent-needs): Cherry Tree, Maximum Gain Walk, Gas Station, To Be Discontinued, Wildflower
- [Children multiply](#children-multiply): Tree Colorings
<!-- ideas:end -->

## Return only what the parent needs
**Idea:** decide what the parent has to know about a child. Join the values of the children, then return the same type of value.

### Cherry Tree
- 3 yes/no values: can this subtree be finished with 0, 1, 2 shakes (mod 3)

[Open the question](../../../Questions/2184F-Cherry-Tree.md)

### Maximum Gain Walk
- two values: best if we come back, best if we end inside

[Open the question](../../../Questions/663466E-Maximum-Gain-Walk.md)

### Gas Station
- how much fuel is left for the worst path coming up

[Open the question](../../../Questions/106084J-Gas-Station.md)

### To Be Discontinued
- the deadline of a node is 1 less than the smallest deadline of its children

[Open the question](../../../Questions/106185E-To-Be-Discontinued.md)

### Wildflower
- the length of each branch, to compare them where they join

[Open the question](../../../Questions/2117F-Wildflower.md)

## Children multiply
**Idea:** the subtrees of two children don't affect each other. So the ways of the children are multiplied.

### Tree Colorings
- each child gives its own ways + 2 (all blue or all yellow)

[Open the question](../../../Questions/2112E-Tree-Colorings.md)
