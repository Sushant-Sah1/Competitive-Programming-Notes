# Modulo and Remainders

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
`a%m` = what is left after dividing by m. Many different numbers become the same, only m different ones are left.

- (a+b)%m, (a*b)%m: take mod at each step
- (a-b): use `(a-b+m)%m`, it can be negative
- a/b: multiply with the inverse, see [Binpow and Mod Inverse](../Binpow/Theory.md)

## Use it when only the remainder matters
"Divisible by m", "multiple of m": the actual sum doesn't matter, only sum%m. So the states are 0 to m-1.

## Same remainder means divisible
If two prefix sums have the same remainder mod m, the sum between them is divisible by m. With m+1 prefix sums (including the empty one), two of them must be the same. So from m elements there is always a subarray with sum divisible by m.

**Use case:** m=3, array 1 1 2. Prefix remainders 0 1 2 1. The 1 is there two times, so the part between them (1 2) has sum 3.

## Never compare after mod
After mod a bigger number can look smaller. Compare the real values first (or something which has the same order), and take mod only for the sum.

## A factorial can become 0
x! contains every number till x. If x>=mod then the mod itself is in it, so x!%mod=0. Important when the mod is small, like 1e6+3.

## Ideas and their questions
<!-- ideas:start -->
- [Only the remainder matters](Questions.md#only-the-remainder-matters): Sum (subsequence divisible by m), Abhinav's Lost Array, Cherry Tree
- [Compare first, mod later](Questions.md#compare-first-mod-later): Yet Another Real Number Problem
- [Factorial of a number >= mod is 0](Questions.md#factorial-of-a-number--mod-is-0): Sakura Adachi and Optimal Sequences
<!-- ideas:end -->
