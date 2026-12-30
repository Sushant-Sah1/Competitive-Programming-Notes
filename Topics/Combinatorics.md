# Combinatorics

- **Exactly from at least:** `exactly(x) = atLeast(x) - atLeast(x+1)`.
- **Counting something twice?** Fix one element that must be chosen (the last, the deepest) and choose the rest from the others.
- **Forced choices don't count.** Take them out before using nCr.
- `C(n, r)` is 0 when `r < 0` or `r > n`. Check it before touching factorial arrays.
- When a direct count gets too messy, try dp: "ways for the first i elements with state j".

Code: [Templates/Maths](../Templates/Maths.md)

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Reverse Partition](../Problems/2285D-Reverse-Partition.md) | 1800 | the last cut is forced, so choose m-1 from x-1 |
<!-- questions:end -->
