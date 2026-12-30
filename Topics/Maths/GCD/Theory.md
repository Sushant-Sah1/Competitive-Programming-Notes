# GCD

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
gcd(a,b) = the biggest number which divides both. In C++ `gcd(a,b)` works directly, in O(log).

**Use case:** gcd(12,18)=6. Both are multiples of 6: 6*2 and 6*3, and 2 and 3 have nothing in common.

## Divide by it
If gcd(A,B)=G, write A=G*p and B=G*q. Then gcd(p,q)=1. The question becomes about coprime numbers, which is easier.

## Steps of x and y
With +x, -x, +y, -y we can reach any multiple of gcd(x,y), and nothing else. So everything is divided in groups by the remainder mod gcd(x,y).

Example: x=6, y=4. 6-4=2, so all even distances are possible, odd ones never.

## Coprime numbers are near
Two random numbers are coprime about 60% of the time. So to find a coprime pair, trying a few near the ends is enough even if the numbers are 1e18.

## Ideas and their questions
<!-- ideas:start -->
- [Reach by steps of x and y](Questions.md#reach-by-steps-of-x-and-y): Stepan and Permutation
- [Divide by the gcd and look for coprimes](Questions.md#divide-by-the-gcd-and-look-for-coprimes): Problem about GCD
<!-- ideas:end -->
