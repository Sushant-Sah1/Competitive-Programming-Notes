# Prefix Sums

- Sum of [l, r] = `pre[r] - pre[l-1]`.
- Comparing two arrays block by block: look at the prefix sum of their **difference**. Equal prefix means difference 0.
- Adding v at one position adds v to **every prefix from there on**. Adding v at i and removing it at j changes only the range between them.
- "How many times does value X appear in this range": keep sorted positions of each value and use `lower_bound` twice.
- Many "add v on [l, r]" updates, then read once: difference array.

Code: [Templates/Arrays](../Templates/Arrays.md)

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Reverse Partition](../Problems/2285D-Reverse-Partition.md) | 1800 | one update on `a` becomes "add v on a range" of the prefix difference |
<!-- questions:end -->
