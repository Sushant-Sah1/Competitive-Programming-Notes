# Subsequences: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [How far can we look](#how-far-can-we-look): Longest Max Min Subsequence
- [Count by copies](#count-by-copies): 0mar and Alternating Sums
- [Fix what we don't know yet](#fix-what-we-dont-know-yet): Rank Subsequence
<!-- ideas:end -->

## How far can we look
**Idea:** while building the best one, the next element must be before the last chance of every needed value.

### Longest Max Min Subsequence
- limit = smallest last occurrence of the unused values, two priority queues for the max and min

[Open the question](../../../Questions/2001D-Max-Min-Subsequence.md)

## Count by copies
**Idea:** in a sorted array, only how many copies of each value are taken matters.

### 0mar and Alternating Sums
- an even number of each value, or one pair x,x+1 with odd numbers

[Open the question](../../../Questions/2246C-0mar-and-Alternating-Sums.md)

## Fix what we don't know yet
**Idea:** if a condition depends on the final length, fix the final length and put it in the state.

### Rank Subsequence
- dp with the final length j fixed

[Open the question](../../../Questions/2249A-Rank-Subsequence.md)
