# Bit templates

```cpp
// bits
bool has(ll x, int i) { return x >> i & 1; }
ll on(ll x, int i) { return x | (1LL << i); }
ll off(ll x, int i) { return x & ~(1LL << i); }
ll flip(ll x, int i) { return x ^ (1LL << i); }
bool isSubmask(ll m, ll x) { return (m & x) == m; }
ll xorUpTo(ll n) {                           // 0 ^ 1 ^ ... ^ n
    if (n % 4 == 0) return n;
    if (n % 4 == 1) return 1;
    if (n % 4 == 2) return n + 1;
    return 0;
}
```
**Trap:** write `1LL << i`. Plain `1 << i` breaks from i = 31.

Built in: `__builtin_popcountll(x)` counts bits, `63 - __builtin_clzll(x)` is the highest bit, `__builtin_ctzll(x)` is the lowest bit. The last two need x > 0.

## All submasks
```cpp
// submasks
vector<int> submasks(int m) {                // includes m and 0
    vector<int> r;
    for (int s = m; ; s = (s - 1) & m) { r.push_back(s); if (s == 0) break; }
    return r;
}
```
Doing this for every mask of n bits takes 3^n steps in total.
