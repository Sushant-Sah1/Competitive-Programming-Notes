# XOR From 0 To n: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Remove the bad numbers by XORing them again](#remove-the-bad-numbers-by-xoring-them-again): XORificator 3000
<!-- ideas:end -->

## Remove the bad numbers by XORing them again
**Idea:** XOR of a full range is O(1). If some numbers are not allowed, find their XOR separately and XOR it with the total. They cancel.

### XORificator 3000
- bad numbers have `x%(2^i)==k`, so their last i bits are always k and the upper part goes 0,1,2,...
- upper part: `xorn(c-1)<<i`, where c is the count of bad numbers
- last i bits: k if c is odd, else 0

[Open the question](../../../Questions/2036F-XORificator-3000.md)
