# Expectation

**Expected total = sum of the expected value of each small part**, even when the parts depend on each other.

1. Break the total into small yes/no parts (each pair, each seat, each window).
2. Find the chance of one part.
3. Add them up.

- Random permutation: two fixed places get any ordered pair of different positions with chance `1/(n(n-1))`.
- Counting version of the same idea: instead of scoring every subarray, count in how many subarrays each pair appears.
- Under mod, divide by multiplying with the inverse.

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Zhily and Barknights](../Problems/2224D-Zhily-and-Barknights.md) | 1600 | add up the chance of each pair instead of counting arrangements |
<!-- questions:end -->
