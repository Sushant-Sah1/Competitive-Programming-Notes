# Counting Over All Subarrays: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Count for each element how many subarrays it is in](#count-for-each-element-how-many-subarrays-it-is-in): Total Matching Pairs, Prefix Maximum Invariance
- [Fix one end](#fix-one-end): Good Schedule
- [Walls cut the array](#walls-cut-the-array): Exquisite Array
- [Number of blocks in a range](#number-of-blocks-in-a-range): Masha and the Garland
<!-- ideas:end -->

## Count for each element how many subarrays it is in
**Idea:** answer = sum over the elements (or pairs) of the number of subarrays where it counts. Left choices * right choices.

### Total Matching Pairs
- a pair is in (i+1)*(n-j) windows. Keep the sum of (i+1) for each value

[Open the question](../../../Questions/696453D-Total-Matching-Pairs.md)

### Prefix Maximum Invariance
- position i counts if l is at or before the last bigger element: (j+1)*(n-i)

[Open the question](../../../Questions/2137F-Prefix-Max-Invariance.md)

## Fix one end
**Idea:** for a fixed beginning, find how far the end can go.

### Good Schedule
- go i from the back, and for each beginning know the first bad day

[Open the question](../../../Questions/2230D-Good-Schedule.md)

## Walls cut the array
**Idea:** when some neighbours can't be together, count len*(len-1)/2 for each segment. If the walls are added one by one, only one segment changes.

### Exquisite Array
- increasing k only adds walls

[Open the question](../../../Questions/2184E-Exquisite-Array.md)

## Number of blocks in a range
**Idea:** blocks in l..r = 1 + number of changes inside, so a prefix count of changes answers each query.

### Masha and the Garland
- compare with 0101..., and the answer is blocks/2

[Open the question](../../../Questions/2244E-Masha-and-the-Garland.md)
