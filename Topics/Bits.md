# Bits

- **Think bit by bit.** To build the smallest or biggest number, go from the highest bit.
- The highest bit decides: 10000 is bigger than 01111.
- `x + y = (x ^ y) + 2 * (x & y)` and `x | y = (x & y) + (x ^ y)`.
- `x | y` is never smaller than x or y. `x & y` is never bigger.
- `m` is a submask of `x`: `(m & x) == m`. Keep the brackets, because `==` runs before `&`.
- XOR is biggest when the high bits appear an odd number of times.
- Every number from 0 to x can be made from the pieces 1, 2, 4, ..., rest. Example for 13: 1, 2, 4, 6.

Code: [Templates/Bits](../Templates/Bits.md)

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Strange Test](../Problems/1632C-Strange-Test.md) | 1600 | build the best B bit by bit from the highest bit; submask and supermask checks |
<!-- questions:end -->
