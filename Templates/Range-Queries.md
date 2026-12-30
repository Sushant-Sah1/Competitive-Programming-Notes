# Range query templates

| Need | Use |
|---|---|
| Sums, no updates | prefix sums |
| Change one value, sum of a range | Fenwick |
| Change one value, min / max / gcd of a range | segment tree |
| Add on a range, min / max / sum of a range | lazy segment tree |

## Fenwick (0-based)
```cpp
// fenwick
struct Fenwick {
    vector<ll> bit;
    Fenwick(int n) : bit(n) {}
    void add(int i, ll v) { for (; i < (int)bit.size(); i |= i + 1) bit[i] += v; }
    ll sum(int r) { ll s = 0; for (; r >= 0; r = (r & (r + 1)) - 1) s += bit[r]; return s; }
    ll sum(int l, int r) { return sum(r) - sum(l - 1); }
};
```

## Segment tree (0-based)
Change `op` and `ID` together: min with a huge number, max with a tiny one, gcd or sum with 0.
```cpp
// segtree
struct SegTree {
    static constexpr ll ID = LLONG_MAX;
    static ll op(ll a, ll b) { return min(a, b); }
    int n; vector<ll> t;
    SegTree(const vector<ll>& a) : n(a.size()), t(2 * a.size(), ID) {
        for (int i = 0; i < n; i++) t[n + i] = a[i];
        for (int i = n - 1; i > 0; i--) t[i] = op(t[2*i], t[2*i+1]);
    }
    void set(int i, ll v) { for (t[i += n] = v; i > 1; ) { i /= 2; t[i] = op(t[2*i], t[2*i+1]); } }
    ll get(int l, int r) {                       // both ends included
        ll a = ID, b = ID;
        for (l += n, r += n + 1; l < r; l /= 2, r /= 2) {
            if (l & 1) a = op(a, t[l++]);
            if (r & 1) b = op(t[--r], b);
        }
        return op(a, b);
    }
};
```

## Lazy segment tree (add on a range, min of a range)
```cpp
// lazy
struct LazySeg {
    int n; vector<ll> mn, add;
    LazySeg(int n) : n(n), mn(4 * n), add(4 * n) {}
    void update(int l, int r, ll v) { update(1, 0, n - 1, l, r, v); }
    ll get(int l, int r) { return get(1, 0, n - 1, l, r); }
private:
    void update(int x, int lo, int hi, int l, int r, ll v) {
        if (r < lo || hi < l) return;
        if (l <= lo && hi <= r) { mn[x] += v; add[x] += v; return; }
        int mid = (lo + hi) / 2;
        update(2*x, lo, mid, l, r, v); update(2*x+1, mid + 1, hi, l, r, v);
        mn[x] = min(mn[2*x], mn[2*x+1]) + add[x];
    }
    ll get(int x, int lo, int hi, int l, int r) {
        if (r < lo || hi < l) return LLONG_MAX / 2;
        if (l <= lo && hi <= r) return mn[x];
        int mid = (lo + hi) / 2;
        return min(get(2*x, lo, mid, l, r), get(2*x+1, mid + 1, hi, l, r)) + add[x];
    }
};
```
