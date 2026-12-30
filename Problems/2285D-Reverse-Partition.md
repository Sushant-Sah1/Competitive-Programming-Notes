# Reverse Partition
[2285D](https://codeforces.com/problemset/problem/2285/D) | Rating: 1800 | Status: solved after contest | `#partition` `#prefix-sums` `#combinatorics`

**Topics**
- [Partition](../Topics/Partition.md): find which cut places are allowed, then choose among them
- [Prefix Sums](../Topics/Prefix-Sums.md): one update on `a` becomes "add v on a range" of the prefix difference
- [Combinatorics](../Topics/Combinatorics.md): the last cut is forced, so choose m-1 from x-1

## Problem
Cut the array into exactly `m` blocks so that every block has the same sum in `a` and in reversed `a`. Each query adds `v` to one element (only for that query). Count the ways to cut, mod 1e9+7. n, q <= 2e5.

## Logic flow
1. Let `D[i] = prefix(a, i) - prefix(reversed a, i)`.
2. All blocks match only if both prefix sums are equal at every cut, so a cut after `i` is allowed only when `D[i] = 0`.
3. Let `x` be the number of places with `D[i] = 0`. The last place always counts, because both arrays have the same total.
4. The last cut is forced, so choose the other m-1: `C(x-1, m-1)`. If `x < m`, the answer is 0.
5. Adding `v` at position `i` changes `D` only from `i` up to just before its mirror `n+1-i`:
   - `i` on the left half: `D` grows by `v` there
   - `i` on the right half: `D` drops by `v` there
6. New `x` = old `x` - zeros in that range + places in that range that now become 0 (they were `-v` or `v`).

```
a          1  2  3  2  1        add 1 at position 2 (its mirror is 4)
D          0  0  0  0  0
new D      0  1  1  0  0        only positions 2 and 3 changed
x = 3, m = 2  ->  C(2, 1) = 2
```

## Key idea
Store, for each value of `D`, the sorted list of places where it appears. "How many times does this value appear in this range" is then two `lower_bound` calls.

## What went wrong
First idea was a prefix count for every value at every index, which is n*n. Keeping only the indexes where each value appears fixes it.

## Keep in mind
If `i` is the middle element, it is its own mirror and nothing changes.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/158823): same idea and same O((n+q) log n).

## My pages
![Reverse Partition, page 1](../images/2285D-1.png)
![Reverse Partition, page 2](../images/2285D-2.png)

<details><summary><b>Code</b> (your accepted solution, shortened)</summary>

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll mod = 1e9 + 7;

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

vector<ll> fact(200001, 1);

ll nCr(ll n, ll r) {
    if (r < 0 || r > n) return 0;
    return fact[n] * binpow(fact[r], mod - 2) % mod * binpow(fact[n - r], mod - 2) % mod;
}

void f() {
    ll n, m, q; cin >> n >> m >> q;
    vector<ll> a(n);
    for (auto &x : a) cin >> x;

    map<ll, vector<ll>> pos;          // value of D -> places where it appears
    ll d = 0;
    for (ll i = 0; i < n; i++) {
        d += a[i] - a[n - 1 - i];
        pos[d].push_back(i);
    }
    // how many times val appears in D[l..r-1]
    auto cnt = [&](ll val, ll l, ll r) -> ll {
        auto it = pos.find(val);
        if (it == pos.end()) return 0;
        auto &v = it->second;
        return lower_bound(v.begin(), v.end(), r) - lower_bound(v.begin(), v.end(), l);
    };
    ll zeros = pos[0].size();

    while (q--) {
        ll i, v; cin >> i >> v;
        i--;
        ll j = n - 1 - i, x = zeros;
        if (i < j) x += cnt(-v, i, j) - cnt(0, i, j);
        else if (i > j) x += cnt(v, j, i) - cnt(0, j, i);
        cout << (x < m ? 0 : nCr(x - 1, m - 1)) << "\n";
    }
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    for (ll i = 1; i <= 200000; i++) fact[i] = fact[i - 1] * i % mod;
    int t; cin >> t;
    while (t--) f();
}
```
</details>
