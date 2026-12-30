# Precision

Decimals lose digits, so stay with whole numbers: keep a fraction as a pair, and keep huge numbers in a smaller exact form.

- **Compare fractions by cross multiplying.** `a/b < c/d` is the same as `a*d < c*b` when `b, d > 0`. If a bottom can be negative, move the minus sign to the top first.
- **Check the size of the product.** 1e9 * 1e9 = 1e18 fits in `long long` (limit about 9.2e18). Bigger than that: use `__int128`.
- **Equal fractions can look different.** 1/2 and 2/4 are equal, so in a map they become one key (or two, if you compare them as plain pairs). Add up their counts, and divide by the gcd if you need one form.
- **Too big to store?** Keep it as (odd part, power of 2), or as a list of prime powers.
- **Compare first, take mod later.** After mod, "bigger" means nothing.
- **Fraction answer under mod:** `p/q` is `p * inverse(q)`, never a decimal.
- **Round up without decimals:** `(a + b - 1) / b` for positive a, b.
- **Square root:** take `sqrtl`, then fix it by checking `r*r` and `(r+1)*(r+1)`.
- **Decimals are fine** when the answer itself is a decimal with an allowed error: use `setprecision` and a fixed number of binary search steps (about 100), not `while (r - l > eps)`.

Code: [Templates/Precision](../Templates/Precision.md)

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Zhily and Barknights](../Problems/2224D-Zhily-and-Barknights.md) | 1600 | compare b_x/b_y with a_j/a_i as pairs, never as decimals |
<!-- questions:end -->
