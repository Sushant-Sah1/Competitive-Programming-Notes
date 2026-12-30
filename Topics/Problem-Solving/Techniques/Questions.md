# Problem Solving Techniques: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Start from the finished state](#start-from-the-finished-state): Goods on the Shelf, Simons and Beating Peaks
- [Put the operations in one order](#put-the-operations-in-one-order): Unstable Elements, Sakura Adachi and Optimal Sequences
- [Get close first, then fix the difference](#get-close-first-then-fix-the-difference): Reachability and Tree
- [Don't repeat what is known](#dont-repeat-what-is-known): Interactive Graph (Hard)
<!-- ideas:end -->

## Start from the finished state
**Idea:** the finished state has only a few forms. Take it and work backwards, or fix one part of it.

### Goods on the Shelf
- one swap on the finished array gives at most 3 segments of a value
- so only the places next to the main body have to be tried

[Open the question](../../../Questions/2233D-Goods-on-the-Shelf.md)

### Simons and Beating Peaks
- the finished array has one valley. Fix it, and count what has to be removed on both sides

[Open the question](../../../Questions/2205D-Simons-and-Beating-Peaks.md)

## Put the operations in one order
**Idea:** if the operations cancel each other, any sequence can be changed to a simple order. Then only the count of each one is left.

### Unstable Elements
- all deletes first, then all duplicates

[Open the question](../../../Questions/2242C-Unstable-Elements.md)

### Sakura Adachi and Optimal Sequences
- going backwards from b, the order is forced: subtract the odd bits, then halve

[Open the question](../../../Questions/2171G-Sakura-Adachi.md)

## Get close first, then fix the difference
**Idea:** don't aim for the exact answer directly. Reach a simple state near it, and then see what smallest change gives the rest.

### Reachability and Tree
- n-1 pairs are easy, then find what gives exactly one more

[Open the question](../../../Questions/2112D-Reachability-and-Tree.md)

## Don't repeat what is known
**Idea:** while going through a list, some parts can't give anything new. Know how long they are, and jump over them.

### Interactive Graph (Hard)
- skip count[v] paths when v is already explored

[Open the question](../../../Questions/2196C2-Interactive-Graph.md)
