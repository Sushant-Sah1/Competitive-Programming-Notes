# Bit Manipulation

- it is always good to see the cases bit by bit
- a number with highest bit n is always greater than a number with a lower highest bit, 10000 > 01111
- `x|y = (x&y) + (x^y)`
- if a,b<=n then `a|b<=2*n`
- to make a bitwise function maximum, get as many higher bits on as possible
- xor of e and e+1 is 1 when e is even
- every number from 0 to x can be made from the powers of 2 and the remainder, eg 13 -> 1,2,4,6

Template: [XOR from 0 to n](../Templates/XOR-0-to-n.md)

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Strange Test](../Problems/1632C-Strange-Test.md) | 1600 | make B bit by bit from the highest bit |
<!-- questions:end -->
