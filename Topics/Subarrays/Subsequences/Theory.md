# Subsequences

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Remove some elements, the order of the rest stays. An array has 2^n subsequences, so they can never be listed for a big n.

## How to think
- **take or not take** each element: dp, what must be known about the taken ones? (the last one, the count, the max)
- **counting:** how many copies of each value are taken, and do the positions matter?
- **the best one in some order:** build it from left to right. For each place, know how far you can look without losing something needed.
- if the array is sorted, or the order doesn't matter, it is only a subset

## Useful
- longest increasing: [LIS](../../DP/LIS/Theory.md), common to two: [LCS](../../DP/LCS/Theory.md)
- from c equal elements, an even count can be taken in 2^(c-1) ways, and odd also in 2^(c-1)

## Ideas and their questions
<!-- ideas:start -->
- [How far can we look](Questions.md#how-far-can-we-look): Longest Max Min Subsequence
- [Count by copies](Questions.md#count-by-copies): 0mar and Alternating Sums
- [Fix what we don't know yet](Questions.md#fix-what-we-dont-know-yet): Rank Subsequence
<!-- ideas:end -->
