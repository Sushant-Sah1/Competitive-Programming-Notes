# DP on Grids: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [From the cells already solved](#from-the-cells-already-solved): Minimum Path Sum, Unique Paths, Unique Paths II, Triangle, Minimum Falling Path Sum
- [Two moving together](#two-moving-together): Cherry Pickup II
- [The grid changes with a choice](#the-grid-changes-with-a-choice): The Turtle Strikes Back
<!-- ideas:end -->

## From the cells already solved
**Idea:** the grid is fixed and we go only forward. So a cell needs only the ones just before it: min, max or sum.

### Minimum Path Sum
- the base question, above and left

[Open the question](../../../Questions/Minimum-Path-Sum.md)

### Unique Paths
- counting, so add the cell above and the cell on the left

[Open the question](../../../Questions/Unique-Paths.md)

### Unique Paths II
- the same, and an obstacle is 0

[Open the question](../../../Questions/Unique-Paths-II.md)

### Triangle
- the ones above are j-1 and j

[Open the question](../../../Questions/Triangle.md)

### Minimum Falling Path Sum
- 3 cells above, can start and end anywhere

[Open the question](../../../Questions/Minimum-Falling-Path-Sum.md)

## Two moving together
**Idea:** if two paths share something, put both positions in one state. They are in the same row, so the row is stored once.

### Cherry Pickup II
- dp[j][k] for each row, 9 ways to come. Same cell is counted once.

[Open the question](../../../Questions/Cherry-Pickup-II.md)

## The grid changes with a choice
**Idea:** precompute forward and backward, so the best path through any cell is known. Then see if the path goes through the changed cell or around it.

### The Turtle Strikes Back
- through it: loses 2*a
- around it: must pass the region above-right or below-left, so keep a prefix max of both

[Open the question](../../../Questions/2194E-Turtle-Strikes-Back.md)
