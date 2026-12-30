# Bitset: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Subset sum in one line](#subset-sum-in-one-line): Maple and Tree Beauty (Easy and Hard)
<!-- ideas:end -->

## Subset sum in one line
**Idea:** shifting the dp row by v is the same as adding v to every possible sum. `dp=(dp|(dp<<v))` does the full inner loop at once.

### Maple and Tree Beauty (Easy and Hard)
- items = sizes of the levels, target = as big as possible but <=k
- n is 2e5 in the hard version, so the normal subset sum of the easy version is too slow
- after all the levels, loop j from 0 to k and keep the last one with dp[j]==1

[Open the question](../../../Questions/2138C-Maple-and-Tree-Beauty.md)
