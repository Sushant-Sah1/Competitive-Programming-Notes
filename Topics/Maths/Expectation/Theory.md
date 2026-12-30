# Expected Value

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
The average result if the experiment is done many times. Expected value = sum of (value * its chance).

A dice: (1+2+3+4+5+6)/6 = 3.5.

## Linearity of expectation
`E[A+B]=E[A]+E[B]`, **even if A and B depend on each other.**

So don't find the expected value of the whole thing. Break it in small pieces, find it for each piece and add.

For a piece which either happens (1) or not (0), the expected value is just the chance of it.

**Use case:** x men and y women sit in x+y chairs in a line randomly. Expected number of neighbours with opposite gender?
- take one pair of adjacent chairs. Chance of opposite gender = 2*x*y/((x+y)*(x+y-1))
- there are x+y-1 such pairs of chairs, all with the same chance
- total = 2*x*y/(x+y)

For 1 man and 1 woman it is 2*1*1/2 = 1, which is right.

## Answer mod a prime
The answer is a fraction p/q, and they ask for p*binpow(q,mod-2,mod)%mod, see [Binpow and Mod Inverse](../Binpow/Theory.md).

## Similar idea in counting
For "sum over all subarrays of the number of pairs", count for each pair how many subarrays contain it. The same thinking: go piece by piece and not subarray by subarray.

## Ideas and their questions
<!-- ideas:start -->
- [Add the chance of each pair](Questions.md#add-the-chance-of-each-pair): Zhily and Barknights
<!-- ideas:end -->
