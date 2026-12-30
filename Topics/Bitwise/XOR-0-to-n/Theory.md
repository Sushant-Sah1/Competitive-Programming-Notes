# XOR From 0 To n

[Questions for this](Questions.md) | [Home](../../../README.md)

## The pattern
Let f(n) = 0^1^2^...^n. It repeats every 4:

| n%4 | f(n) |
|---|---|
| 0 | n |
| 1 | 1 |
| 2 | n+1 |
| 3 | 0 |

## Why
An even number and its next odd have XOR 1: 4^5=1, 6^7=1.

So take 4 numbers together: (4^5)^(6^7) = 1^1 = 0. Every full group of 4 (starting from a multiple of 4) gives 0. Only the left over numbers matter:
- n%4==3: everything is in full groups, so 0
- n%4==0: only n is left, so n
- n%4==1: n-1 and n are left, so 1
- n%4==2: n-2, n-1 and n are left, 1^n. n is even so it is n+1

## Template
```cpp
ll xorn(ll n){
    if(n%4==0){
        return n;
    }else if(n%4==1){
        return 1;
    }else if(n%4==2){
        return n+1;
    }else{
        return 0;
    }
}
```

**Use case:** XOR of all the numbers from l to r in O(1). XOR from 0 to r, then remove 0 to l-1 by XORing it again.
```cpp
ll ans=xorn(r)^xorn(l-1);
```
Eg l=3, r=6: xorn(6)=7, xorn(2)=3, 7^3=4. And 3^4^5^6=4.

## What to look for
- XOR of a range of continuous numbers, with a limit like 1e18
- XOR of numbers with a fixed gap which is a power of 2, eg 3,11,19 (gap 8). The last bits are always the same, and the upper part goes 0,1,2... so the same pattern can be used on it.

## Ideas and their questions
<!-- ideas:start -->
- [Remove the bad numbers by XORing them again](Questions.md#remove-the-bad-numbers-by-xoring-them-again): XORificator 3000
<!-- ideas:end -->
