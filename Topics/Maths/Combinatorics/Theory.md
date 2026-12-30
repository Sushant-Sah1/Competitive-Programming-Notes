# Combinatorics

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Counting in how many ways something can be done, without listing all of them.

- choices one after the other: **multiply**
- different cases which can't happen together: **add**
- n different things in a line: n!
- choose r out of n: `nCr = n!/(r!*(n-r)!)`
- n things in a line where some are the same: n!/(c1!*c2!*...)

## Binpow
a^b with a loop is O(b). Binpow does it in O(log b), by using a^b = (a*a)^(b/2).

- if b is odd, take one a out into res
- then square a and halve b
```cpp
long long binpow(long long a, long long b, long long m) {
    a %= m;
    long long res = 1;
    while (b > 0) {
        if (b & 1)
            res = res * a % m;
        a = a * a % m;
        b >>= 1;
    }
    return res;
}
```
**Use case:** 3^5

| b | res | a |
|---|---|---|
| 5 (odd) | 3 | 9 |
| 2 | 3 | 81 |
| 1 (odd) | 243 | |

## Dividing with mod
We can't divide after taking mod. When the mod is prime, multiply by the inverse:

`x/y` becomes `x*binpow(y,mod-2,mod)`

Example: 6/3 with mod 7. binpow(3,5,7) = 243%7 = 5. 6*5 = 30, and 30%7 = 2.

## nCr
Make `fact` once in main and pass it to `f`.
```cpp
vector<ll>fact={1};
ll mod=998244353;
for(ll i=1;i<=2e5;i++){
    fact.push_back((fact.back()*i)%mod);
}
```
Then (only when n>=r and r>=0):
```cpp
ll x=fact[n];
x=(x*binpow(fact[r],mod-2,mod))%mod;
x=(x*binpow(fact[n-r],mod-2,mod))%mod;
```
**Use case:** 5C2 = 120/(2*6) = 10.

## Exactly = at least - at least one more
If f(x) = ways to get **at least** x, then ways to get exactly x is `f(x)-f(x+1)`.

"At least" is easier, because we only fix what is needed and leave the rest free.

## When the choices overlap
If the same set is counted from many places, **fix one point** which every set has exactly once (like the lowest one, the last one, the biggest one) and choose the rest from the others.

## Even or odd number of elements
From c things, the subsets of even size are 2^(c-1), and the ones of odd size are also 2^(c-1).

## Keep in mind
- check that n is not smaller than r, and that r is not negative
- after a subtraction use (a-b+mod)%mod
- if the mod is small (like 1e6+3), fact[x] is 0 for x>=mod
- count the cases of small n by hand and compare

## Ideas and their questions
<!-- ideas:start -->
- [Exactly from at least](Questions.md#exactly-from-at-least): Counting Is Fun
- [Fix one point so that nothing overlaps](Questions.md#fix-one-point-so-that-nothing-overlaps): Counting Is Fun
- [Choose the places, then multiply](Questions.md#choose-the-places-then-multiply): Reverse Partition, Madoka and The Corruption Scheme
- [Same things in a line](Questions.md#same-things-in-a-line): Even String, Sakura Adachi and Optimal Sequences
- [Even or odd number of copies](Questions.md#even-or-odd-number-of-copies): 0mar and Alternating Sums
- [Multiply the independent parts](Questions.md#multiply-the-independent-parts): Root was Built by Love, Broken by Destiny, Wildflower, Tree Colorings, The Infero Selection Mystery
<!-- ideas:end -->
