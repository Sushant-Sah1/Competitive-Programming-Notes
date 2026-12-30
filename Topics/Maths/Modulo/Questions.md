# Modulo and Remainders: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Only the remainder matters](#only-the-remainder-matters): Sum (subsequence divisible by m), Abhinav's Lost Array, Cherry Tree
- [Compare first, mod later](#compare-first-mod-later): Yet Another Real Number Problem
- [Factorial of a number >= mod is 0](#factorial-of-a-number--mod-is-0): Sakura Adachi and Optimal Sequences
<!-- ideas:end -->

## Only the remainder matters
**Idea:** keep only 0 to m-1, not the real sum.

### Sum (subsequence divisible by m)
- dp over remainders, and for n>=m two prefix sums must have the same remainder, so always yes

[Open the question](../../../Questions/694932J-Sum.md)

### Abhinav's Lost Array
- values till 1e9 become 3 types

[Open the question](../../../Questions/696453G-Abhinavs-Lost-Array.md)

### Cherry Tree
- count%3 for each subtree

[Open the question](../../../Questions/2184F-Cherry-Tree.md)

## Compare first, mod later
**Idea:** the value after mod is useless for comparing. Keep something else which can be compared.

### Yet Another Real Number Problem
- keep (odd part, number of 2s) to compare, and only the sum is in mod

[Open the question](../../../Questions/2035D-Real-Number-Problem.md)

## Factorial of a number >= mod is 0
**Idea:** look at the mod in the statement. If it is small, the factorials can be 0.

### Sakura Adachi and Optimal Sequences
- mod is 1e6+3, and the number of additions can be more than that

[Open the question](../../../Questions/2171G-Sakura-Adachi.md)
