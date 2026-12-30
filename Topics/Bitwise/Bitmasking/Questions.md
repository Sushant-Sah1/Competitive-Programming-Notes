# Bitmasking: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Least elements needed to cover some bits](#least-elements-needed-to-cover-some-bits): Drama
<!-- ideas:end -->

## Least elements needed to cover some bits
**Idea:** when values are small, find for every mask the least number of elements whose OR is that mask. Then to cover some bits, check all the masks which contain them.

### Drama
- a[i]<128 so there are only 128 masks, n does not matter
- the prefix still needs some higher bits (`ex`), and we want to add the least elements for it
- minimum of `minreq[m]` over the masks with `(ex&m)==ex`

[Open the question](../../../Questions/2294D-Drama.md)
