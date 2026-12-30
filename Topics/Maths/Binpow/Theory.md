# Binpow and Mod Inverse

[Home](../../../README.md)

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

## Keep in mind
- the mod must be prime (1e9+7 and 998244353 are), and y must not be a multiple of it
- take mod after each multiplication

## Used in
- [Combinatorics](../Combinatorics/Theory.md): nCr has a division
- [Expected Value](../Expectation/Theory.md): the answer is a fraction p/q under mod
