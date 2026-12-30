# Combinatorics: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Exactly from at least](#exactly-from-at-least): Counting Is Fun
- [Fix one point so that nothing overlaps](#fix-one-point-so-that-nothing-overlaps): Counting Is Fun
- [Choose the places, then multiply](#choose-the-places-then-multiply): Reverse Partition, Madoka and The Corruption Scheme
- [Same things in a line](#same-things-in-a-line): Even String, Sakura Adachi and Optimal Sequences
- [Even or odd number of copies](#even-or-odd-number-of-copies): 0mar and Alternating Sums
- [Multiply the independent parts](#multiply-the-independent-parts): Root was Built by Love, Broken by Destiny, Wildflower, Tree Colorings, The Infero Selection Mystery
<!-- ideas:end -->

## Exactly from at least
**Idea:** f(x) = ways with at least x. Exactly x = f(x)-f(x+1).

### Counting Is Fun
- putting 1 to c on a path gives cost at least c, so subtract the same for c+1

[Open the question](../../../Questions/106179E-Counting-Is-Fun.md)

## Fix one point so that nothing overlaps
**Idea:** if the same choice can be counted from two places, fix one special element of it. Then choose the rest from what is allowed.

### Counting Is Fun
- fix the lowest edge, and choose the other c-1 from the edges above it

[Open the question](../../../Questions/106179E-Counting-Is-Fun.md)

## Choose the places, then multiply
**Idea:** find how many places are allowed, then it is only nCr.

### Reverse Partition
- x places are allowed for a cut, the last one is fixed, so `(x-1)C(m-1)`

[Open the question](../../../Questions/2285D-Reverse-Partition.md)

### Madoka and The Corruption Scheme
- a player who needs i flips = choose which i of the n rounds are lost, C(n,i)

[Open the question](../../../Questions/1717D-Madoka-and-Corruption.md)

## Same things in a line
**Idea:** n!/(c1!*c2!*...), because swapping two same ones gives nothing new.

### Even String
- arrangements of one side are (places)!/(product of c[i]!)

[Open the question](../../../Questions/2086D-Even-String.md)

### Sakura Adachi and Optimal Sequences
- the additions before the first doubling: D!/product((b[i]-a[i])!)
- the additions between two doublings are all on different elements, so just num!

[Open the question](../../../Questions/2171G-Sakura-Adachi.md)

## Even or odd number of copies
**Idea:** from c copies, an even number can be taken in 2^(c-1) ways, and an odd number also in 2^(c-1).

### 0mar and Alternating Sums
- every value must be taken an even number of times
- with an odd number of -1, one pair x,x+1 is taken an odd number of times

[Open the question](../../../Questions/2246C-0mar-and-Alternating-Sums.md)

## Multiply the independent parts
**Idea:** if the choice in one part doesn't change the choices in another, multiply their ways.

### Root was Built by Love, Broken by Destiny
- the leaves of each node can be in any order: product of the factorials, then *2 for each flip

[Open the question](../../../Questions/2127D-Root-was-Built-by-Love.md)

### Wildflower
- the free nodes give 2 ways each

[Open the question](../../../Questions/2117F-Wildflower.md)

### Tree Colorings
- product of (ways+2) over the children

[Open the question](../../../Questions/2112E-Tree-Colorings.md)

### The Infero Selection Mystery
- each free cycle has 2 ways: 2^cycles

[Open the question](../../../Questions/696453E-Infero-Mystery.md)
