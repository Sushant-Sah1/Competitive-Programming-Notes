# Precision

- we can't use decimals, they lose accuracy. Store the fraction as a pair {num,den}
- to compare a/b and c/d check `a*d<c*b`
- also for very large numbers that can't be stored directly

Template: [Fraction](../Templates/Fraction.md)

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Zhily and Barknights](../Questions/2224D-Zhily-and-Barknights.md) | 1600 | compare b_x/b_y with a_j/a_i as pairs, not decimals |
<!-- questions:end -->
