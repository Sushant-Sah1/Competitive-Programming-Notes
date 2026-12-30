# Array templates

## Prefix sums
```cpp
// prefix
vector<ll> prefixSum(const vector<ll>& a) {  // sum of a[l..r] = p[r+1] - p[l]
    vector<ll> p(a.size() + 1);
    for (size_t i = 0; i < a.size(); i++) p[i+1] = p[i] + a[i];
    return p;
}
struct Prefix2D {
    vector<vector<ll>> p;
    Prefix2D(const vector<vector<ll>>& g) : p(g.size() + 1, vector<ll>(g[0].size() + 1)) {
        for (size_t i = 0; i < g.size(); i++)
            for (size_t j = 0; j < g[0].size(); j++) p[i+1][j+1] = g[i][j] + p[i][j+1] + p[i+1][j] - p[i][j];
    }
    ll sum(int r1, int c1, int r2, int c2) { // both corners included, 0-based
        return p[r2+1][c2+1] - p[r1][c2+1] - p[r2+1][c1] + p[r1][c1];
    }
};
```

## Difference array
Add v on [l, r]: `d[l] += v; d[r+1] -= v;` After all updates, take prefix sums once.

## Sliding window
```cpp
// window
// longest subarray with sum <= k, all values >= 0
int longest(const vector<ll>& a, ll k) {
    ll sum = 0; int best = 0;
    for (int l = 0, r = 0; r < (int)a.size(); r++) {
        sum += a[r];
        while (sum > k && l <= r) sum -= a[l++];
        best = max(best, r - l + 1);
    }
    return best;
}
```
**Trap:** with negative values this breaks. Use prefix sums with a map or set.

## Binary search on the answer
```cpp
// bsearch
// ok(x) is false...false true...true. Returns the first true, or hi if none below hi.
template <class F> ll firstTrue(ll lo, ll hi, F ok) {
    while (lo < hi) {
        ll mid = lo + (hi - lo) / 2;
        if (ok(mid)) hi = mid; else lo = mid + 1;
    }
    return lo;
}
```
For "largest x that works", find the first x that fails and subtract 1.
