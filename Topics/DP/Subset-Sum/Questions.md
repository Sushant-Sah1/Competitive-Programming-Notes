# Subset Sum: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Take it or not take it](#take-it-or-not-take-it): Subset Sum Problem
- [Two groups means only one group has to be made](#two-groups-means-only-one-group-has-to-be-made): Partition Equal Subset Sum, Partition Into Two Subsets With Minimum Difference, Maple and Tree Beauty (Easy and Hard)
- [Only the remainder matters](#only-the-remainder-matters): Cherry Tree, Sum (subsequence divisible by m)
<!-- ideas:end -->

## Take it or not take it
**Idea:** a sum is possible if it was possible before this element, or if (sum-element) was possible before it.

### Subset Sum Problem
- the base question, directly the template
- take care which index is the sum and which is the element. The old note mixed them and always gave yes.

[Open the question](../../../Questions/Subset-Sum-Problem.md)

## Two groups means only one group has to be made
**Idea:** if the total is t and one group has sum s, the other one has t-s. So choose only one group, the other is decided.

### Partition Equal Subset Sum
- equal sums means s=t/2, so check if t/2 can be made
- t odd is not possible

[Open the question](../../../Questions/Partition-Equal-Subset-Sum.md)

### Partition Into Two Subsets With Minimum Difference
- difference is t-2*s, so take the biggest possible s which is <=t/2
- one subset sum run gives all the possible s

[Open the question](../../../Questions/Minimum-Sum-Partition.md)

### Maple and Tree Beauty (Easy and Hard)
- items = sizes of the levels. Each level is fully 0 or fully 1
- make the total of 0 levels as big as possible but <=k, then check if the rest fits in n-k

[Open the question](../../../Questions/2138C-Maple-and-Tree-Beauty.md)

## Only the remainder matters
**Idea:** if the total only has to be a multiple of m, don't store the sum. Store which remainders 0 to m-1 are possible. The dp becomes very small.

### Cherry Tree
- each child gives 3 values: can its subtree be done with count%3 = 0, 1, 2
- join the children one by one: remainder j and k give (j+k)%3
- the node itself can be shaken, that adds remainder 1 as possible

[Open the question](../../../Questions/2184F-Cherry-Tree.md)

### Sum (subsequence divisible by m)
- dp over remainders mod m, and the real 0 is stored separately from the empty choice
- n>=m is always yes by pigeonhole on prefix sums, so the dp runs only when n<m

[Open the question](../../../Questions/694932J-Sum.md)
