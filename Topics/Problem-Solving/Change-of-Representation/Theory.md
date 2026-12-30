# Change of Representation

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
The operation or the condition looks strange on the given array. Look at **another array made from it**, where the same thing becomes simple.

## Which ones to try

| Other form | When |
|---|---|
| prefix sum | the operation keeps the total, or moves something between neighbours |
| prefix XOR | something about the XOR of subarrays |
| difference array | the same value is added to a range |
| +1 and -1 | "count of this >= count of that" |

## How to check
Take 3 or 4 general values, do the operation once, and write the prefix sums before and after. See what changed.

**Use case:** a = 5 -3 -2, operation on the second element gives 2 3 -5. Prefix sums before: 5 2 0. After: 2 5 0. So the operation only swapped 5 and 2.

## Ideas and their questions
<!-- ideas:start -->
- [Prefix sums make the operation a swap](Questions.md#prefix-sums-make-the-operation-a-swap): Problem from Yuzhnouralsk
- [Prefix XOR makes a subarray two values](Questions.md#prefix-xor-makes-a-subarray-two-values): XOR Problem
- [Turn "count of this >= count of that" into +1 and -1](Questions.md#turn-count-of-this--count-of-that-into-1-and--1): Predominant Frequency Division
<!-- ideas:end -->
