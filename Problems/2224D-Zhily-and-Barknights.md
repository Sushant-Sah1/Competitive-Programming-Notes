# Zhily and Barknights
[2224D / 2223B](https://codeforces.com/problemset/problem/2224/D) | Rating: 1600 | Status: to submit | `#precision` `#expectation` `#two-pointers`

**Topics**
- [Precision](../Topics/Precision.md): compare b_x/b_y with a_j/a_i as pairs, never as decimals
- [Expectation](../Topics/Expectation.md): add up the chance of each pair instead of counting arrangements
- [Two Pointers](../Topics/Two-Pointers.md): two sorted lists of fractions, one pointer that only moves forward

## Problem
`a` is fixed and `b` is shuffled randomly. `c[i] = a[i] * b[i]`. Find the expected number of inversions of `c`, mod 998244353. n <= 2000, values <= 1e9.

## Logic flow
1. Expected inversions = sum over pairs i < j of the chance that `c[i] > c[j]`.
2. For a fixed (i, j), every ordered pair (b_x, b_y) with x != y lands there with the same chance: `1 / (n(n-1))`.
3. `a_i * b_x > a_j * b_y` is the same as `b_x / b_y > a_j / a_i`.
4. So make one list of all `b_x / b_y` and one list of all `a_j / a_i` (i < j), and sort both.
5. For each a-fraction, count the b-fractions above it. Two pointers do this in one pass.
6. Answer = total count * inverse(n(n-1)).

## What went wrong
- **6 May, TLE on test 3:** counted distinct arrangements with factorials and looped over all values for every fraction. It also had a hidden WA: 1/2 and 2/4 became the same map key, so the second one was skipped. Fails on `a = 6 8 3`, `b = 8 4 2`.
- **4 Dec, TLE on test 3:** the counting was right. The likely cause is a map of up to 4 million pairs, plus two `binpow` calls inside the n*n loop.

## Keep in mind
- Repeated values in `b` don't matter: count positions (x, y), not values.
- 1e9 * 1e9 = 1e18 still fits in `long long`.
- n = 1: no pairs, answer 0.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/153567). Its first solution is the one above. The second uses no fractions: sort all products `a_i * b_k`, count the good pairs with a Fenwick tree, then remove the cases that use the same `b_k` twice, which are `n * inversions(a)`.

<details><summary><b>Code</b> (new version, passes the samples and brute force, not submitted yet)</summary>

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll mod = 998244353;

ll binpow(ll a, ll b) {
    a %= mod;
    ll res = 1;
    while (b > 0) {
        if (b & 1) res = res * a % mod;
        a = a * a % mod;
        b >>= 1;
    }
    return res;
}

// first/second as a fraction
bool cmp(const pair<int,int>& x, const pair<int,int>& y) {
    return 1LL * x.first * y.second < 1LL * y.first * x.second;
}

void f() {
    int n; cin >> n;
    vector<int> a(n), b(n);
    for (auto &x : a) cin >> x;
    for (auto &x : b) cin >> x;
    if (n == 1) { cout << 0 << "\n"; return; }

    vector<pair<int,int>> A, B;
    A.reserve(n * (n - 1) / 2);
    B.reserve(n * (n - 1));
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) A.push_back({a[j], a[i]});
    for (int x = 0; x < n; x++)
        for (int y = 0; y < n; y++)
            if (x != y) B.push_back({b[x], b[y]});
    sort(A.begin(), A.end(), cmp);
    sort(B.begin(), B.end(), cmp);

    ll cnt = 0;
    size_t p = 0;
    for (auto &x : A) {
        while (p < B.size() && !cmp(x, B[p])) p++;   // skip B[p] <= x
        cnt += B.size() - p;
    }
    cout << cnt % mod * binpow(1LL * n * (n - 1), mod - 2) % mod << "\n";
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int t; cin >> t;
    while (t--) f();
}
```
</details>
