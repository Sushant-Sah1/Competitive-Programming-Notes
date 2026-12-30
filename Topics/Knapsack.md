# Knapsack

Signs: pick some items, there is a limit or a target sum, and the order doesn't matter.

| Type | Each item | Weight loop |
|---|---|---|
| 0/1 | at most once | from W down to w |
| Complete | any number of times | from w up to W |
| Multiple | at most cnt times | split cnt into 1, 2, 4, ..., rest, then 0/1 |
| Reachable or not | at most once | bitset: `dp \|= dp << w` |

**Why the direction matters:** going down, `dp[j-w]` still belongs to the previous item, so the item is used once. Going up, it may already contain this item.

- **Fixed from the old note:** if you copy an item `cnt` times, loop **down**. Looping up allows any number of copies.
- Counting ways: items in the outer loop count combinations. Sums in the outer loop count ordered ways.
- Item sizes that add up to at most n have only about sqrt(2n) different values.
- `bitset<N>` needs a constant N, so use the maximum limit.

Code: [Templates/DP](../Templates/DP.md)

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Maple and Tree Beauty (Easy and Hard)](../Problems/2138C-Maple-and-Tree-Beauty.md) | 1800, 2000 | can some level sizes add up to the number of zeros? Bitset for the hard version |
<!-- questions:end -->
