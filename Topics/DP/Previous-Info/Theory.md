# Keep Only the Useful Information

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
To decide something at index i, we need some information about everything before it. Store it while going from left to right.

The simple one is **subarray sum equal to k**: store all the prefix sums in a map, and check if sum-k was seen before.

![information stored at each index](../../../images/previous-info-1.jpg)

## The problem
If we store everything, it can grow too much. All products of the elements till now double with each new element, so it is exponential.

## How to fix it
Ask: **which of these can ever lead to the answer?** Throw away the rest.

- product must become x: only the divisors of x can do it, all others are useless
- sum must be divisible by k: only the remainder is needed
- maximum or minimum: only the best one for each state is needed

So the brute force becomes fast just because it stores less.

## How to think
1. Write the brute force: what do I store till index i?
2. How many different things are there?
3. Which of them can be removed, or are the same for the future?

## What to look for
- the target is fixed (product x, sum k)
- the brute force is easy but the stored list becomes too big

## Ideas and their questions
<!-- ideas:start -->
- [Store only what can still become the answer](Questions.md#store-only-what-can-still-become-the-answer): Valuable Cards
<!-- ideas:end -->
