# Stack: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Remove what can never be useful again](#remove-what-can-never-be-useful-again): Simons and Beating Peaks, Yet Another Real Number Problem
- [Nearest smaller on both sides](#nearest-smaller-on-both-sides): Largest Rectangle in Histogram
- [Binary search in the stack](#binary-search-in-the-stack): Prefix Maximum Invariance
- [Matching brackets](#matching-brackets): Cost of a Bracket Sequence
<!-- ideas:end -->

## Remove what can never be useful again
**Idea:** if the new element is better and closer, the old ones are useless for everything that comes later. Pop them.

### Simons and Beating Peaks
- the stack holds exactly the elements which stay on the left of a[i], so removed = i - size

[Open the question](../../../Questions/2205D-Simons-and-Beating-Peaks.md)

### Yet Another Real Number Problem
- the new element takes the 2s from the top while it is worth it, and pops it

[Open the question](../../../Questions/2035D-Real-Number-Problem.md)

## Nearest smaller on both sides
**Idea:** when an element is popped, the new one is its limit on the right, and the one below it is its limit on the left.

### Largest Rectangle in Histogram
- fix each bar as the height, and spread it till both limits

[Open the question](../../../Questions/Largest-Rectangle-in-Histogram.md)

## Binary search in the stack
**Idea:** the stack is sorted, so find the last element >=x in O(log n) without popping.

### Prefix Maximum Invariance
- pop only with a[i], and binary search for max(a[i],b[i])

[Open the question](../../../Questions/2137F-Prefix-Max-Invariance.md)

## Matching brackets
**Idea:** the stack tells which brackets are matched, and the unmatched ones are `)))(((`.

### Cost of a Bracket Sequence
- remove `(` before the first unmatched `(`, and `)` after it

[Open the question](../../../Questions/2233C-Cost-of-Bracket-Sequence.md)
