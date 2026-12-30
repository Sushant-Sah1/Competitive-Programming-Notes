# Binary Search on the Answer: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Search the value of the last one taken](#search-the-value-of-the-last-one-taken): Bomb
- [Maximise the minimum with a limited cost](#maximise-the-minimum-with-a-limited-cost): Precision Alignment
- [Fix the limit, then do the best under it](#fix-the-limit-then-do-the-best-under-it): Fewer Batteries, Gas Station
- [Search the answer, check it from the biggest part](#search-the-answer-check-it-from-the-biggest-part): Test Generator
<!-- ideas:end -->

## Search the value of the last one taken
**Idea:** if taking the biggest k times is too slow, search the value where we stop. Everything above it is counted by a formula.

### Bomb
- number of takes above m decreases as m increases. Ties at m are added separately

[Open the question](../../../Questions/1996F-Bomb.md)

## Maximise the minimum with a limited cost
**Idea:** fix the minimum, add the cost for each one to reach it, and compare with the limit.

### Precision Alignment
- cost of a lab is 0, m-S, or (m-S)+2e depending on its type

[Open the question](../../../Questions/2275D-Precision-Alignment.md)

## Fix the limit, then do the best under it
**Idea:** when we want the end small but the middle big, fix the limit first. Then under this limit more is always better, so dp or greedy works.

### Fewer Batteries
- dp[v] = max batteries at v, never more than mid

[Open the question](../../../Questions/2110D-Fewer-Batteries.md)

### Gas Station
- for a fixed d, the least number of stations is a greedy on the tree

[Open the question](../../../Questions/106084J-Gas-Station.md)

## Search the answer, check it from the biggest part
**Idea:** the check itself is a greedy from high to low.

### Test Generator
- for a fixed n, go from the highest bit and use each one as many times as possible. If something is left, n is too small

[Open the question](../../../Questions/2203C-Test-Generator.md)
