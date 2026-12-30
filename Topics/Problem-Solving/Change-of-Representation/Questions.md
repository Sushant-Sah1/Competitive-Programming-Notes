# Change of Representation: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Prefix sums make the operation a swap](#prefix-sums-make-the-operation-a-swap): Problem from Yuzhnouralsk
- [Prefix XOR makes a subarray two values](#prefix-xor-makes-a-subarray-two-values): XOR Problem
- [Turn "count of this >= count of that" into +1 and -1](#turn-count-of-this--count-of-that-into-1-and--1): Predominant Frequency Division
<!-- ideas:end -->

## Prefix sums make the operation a swap
**Idea:** if the operation keeps the total, write the prefix sums before and after it.

### Problem from Yuzhnouralsk
- the operation swaps two neighbouring prefix sums, so the answer is the number of inversions

[Open the question](../../../Questions/2289D-Yuzhnouralsk.md)

## Prefix XOR makes a subarray two values
**Idea:** the XOR of a subarray is pref[l-1]^pref[r]. So build the prefix array and not the array itself.

### XOR Problem
- XOR 0 means two equal prefix values, so decide how many times each value appears

[Open the question](../../../Questions/2271C-XOR-Problem.md)

## Turn "count of this >= count of that" into +1 and -1
**Idea:** then the condition is only sum>=0.

### Predominant Frequency Division
- first part: 1 is +1 and the others -1. Second part: 3 is -1 and the others +1

[Open the question](../../../Questions/2242B-Predominant-Frequency-Division.md)
