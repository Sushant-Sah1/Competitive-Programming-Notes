# Precision templates

Ideas: [Topics/Precision](../Topics/Precision.md)

## Fraction as a pair
```cpp
// fraction
struct fraction {
    ll num, den;
    fraction(ll n, ll d) {
        ll g = gcd(n, d);                    // 1/2 and 2/4 get the same form
        if (d < 0) g = -g;                   // keep the bottom positive
        num = n / g; den = d / g;
    }
    bool operator<(const fraction& o) const { return (__int128)num * o.den < (__int128)o.num * den; }
    bool operator==(const fraction& o) const { return num == o.num && den == o.den; }
};
```
Works in `sort`, `map` and `lower_bound`. For millions of fractions skip the gcd and sort plain pairs with a cross-multiply `cmp`, which is faster.

## Whole-number helpers
```cpp
// helpers
ll ceilDiv(ll a, ll b) { return a / b + (a % b > 0); }              // b > 0, a can be negative
ll floorDiv(ll a, ll b) { return a / b - (a % b < 0); }             // b > 0
ll isqrt(ll x) {                                                    // floor of the square root
    ll r = sqrtl((long double)x);
    while (r * r > x) r--;
    while ((r + 1) * (r + 1) <= x) r++;
    return r;
}
```

## Printing __int128
```cpp
// print128
string str(__int128 x) {
    if (x == 0) return "0";
    bool neg = x < 0; if (neg) x = -x;
    string s;
    while (x > 0) { s += char('0' + (int)(x % 10)); x /= 10; }
    if (neg) s += '-';
    reverse(s.begin(), s.end());
    return s;
}
```
