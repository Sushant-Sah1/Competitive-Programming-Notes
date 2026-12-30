# Partition

Cutting an array into blocks. Don't think about blocks first, **think about cut places**.

1. Which places can be a cut? Usually it is a condition on prefix sums.
2. The end of the array is always a cut, so `m` blocks means choosing `m-1` cuts.
3. If allowed places don't affect each other, count with `C(x-1, m-1)`. If they do, use dp over the last cut.

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Reverse Partition](../Problems/2285D-Reverse-Partition.md) | 1800 | find which cut places are allowed, then choose among them |
<!-- questions:end -->
