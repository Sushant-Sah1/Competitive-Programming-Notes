# Pruning

The problem looks too big to brute force, but **only a few cases matter**. Find the limit, then brute force what is left.

Ask:
- Can only the last few / biggest few elements give the best answer?
- Does something double each time? Then there are at most about 30 of them up to 1e9.
- Can the answer only be one of two values? Then one check is enough.
- Can I stop once nothing later can beat the current best?
- Are there only a few places where an operation helps?

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Maple and Tree Beauty (Easy and Hard)](../Problems/2138C-Maple-and-Tree-Beauty.md) | 1800, 2000 | the answer is only `dmin` or `dmin - 1`, so one check is enough |
| [Goods on the Shelf](../Problems/2233D-Goods-on-the-Shelf.md) | 1900 | only a few swaps can help, so try them all |
<!-- questions:end -->
