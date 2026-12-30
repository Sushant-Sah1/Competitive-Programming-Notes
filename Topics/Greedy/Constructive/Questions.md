# Constructive Algorithms: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Solve small blocks and join them](#solve-small-blocks-and-join-them): Different Distances, Dominos are fun
- [A pattern which is always good in the middle](#a-pattern-which-is-always-good-in-the-middle): Anisphia Wynn Palettia and Good Permutations
- [Don't lose an element for ever](#dont-lose-an-element-for-ever): Longest Max Min Subsequence
- [Start from the special place](#start-from-the-special-place): Reachability and Tree
- [Know what is surely safe](#know-what-is-surely-safe): Catshock
<!-- ideas:end -->

## Solve small blocks and join them
**Idea:** if the condition is only about the elements inside a block, then blocks can be joined freely. So solve only the smallest sizes.

### Different Distances
- a block for 2 numbers and one for 3 numbers make every n

[Open the question](../../../Questions/2233B-Different-Distances.md)

### Dominos are fun
- two dominos of the same type make a 2x2 square, and the board is filled by squares

[Open the question](../../../Questions/696453I-Dominos-are-fun.md)

## A pattern which is always good in the middle
**Idea:** find a repeating pattern where every window is good. Only the borders can be bad.

### Anisphia Wynn Palettia and Good Permutations
- `_ x x _ x x` with x = evens, then odd multiples of 3

[Open the question](../../../Questions/2171E-Anisphia.md)

## Don't lose an element for ever
**Idea:** while building the best sequence greedily, never go past the last place where a needed element can still be taken.

### Longest Max Min Subsequence
- the window ends at the smallest last occurrence of the unused values

[Open the question](../../../Questions/2001D-Max-Min-Subsequence.md)

## Start from the special place
**Idea:** find the one place which can give the special thing, and build everything else around it with a fixed pattern.

### Reachability and Tree
- start from the node of degree 2, and alternate in both directions

[Open the question](../../../Questions/2112D-Reachability-and-Tree.md)

## Know what is surely safe
**Idea:** if the exact state is unknown, find something which is always true for it (like parity), and act only when it is safe.

### Catshock
- destroy a node only when the parity says that the cat can't be there

[Open the question](../../../Questions/2154D-Catshock.md)
