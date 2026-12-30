# Stack and Set templates

## Next greater element
```cpp
// nextgreater
vector<int> nextGreater(const vector<ll>& a) {   // index of the next strictly bigger, n if none
    int n = a.size();
    vector<int> r(n, n), st;
    for (int i = 0; i < n; i++) {
        while (!st.empty() && a[st.back()] < a[i]) { r[st.back()] = i; st.pop_back(); }
        st.push_back(i);
    }
    return r;
}
```
When counting subarrays by their maximum, use `<` on one side and `<=` on the other, so equal values are not counted twice.

## Ordered set
```cpp
// oset
// pairs {value, index} allow repeated values and keep erase and find working
typedef __gnu_pbds::tree<pair<ll,int>, __gnu_pbds::null_type, less<pair<ll,int>>, __gnu_pbds::rb_tree_tag,
             __gnu_pbds::tree_order_statistics_node_update> pbds;
// s.order_of_key({x, -1})      how many values are < x
// s.order_of_key({x, INT_MAX}) how many values are <= x
// s.find_by_order(k)           k-th smallest, from 0
```
**Trap:** `less` keeps only one copy of each value. `less_equal` allows repeats, but then `find` and `erase(value)` don't work and `lower_bound` / `upper_bound` swap meaning. Pairs avoid all of this.

## Inversion count
```cpp
// inversions
ll inversions(vector<ll> a) {                    // pairs i < j with a[i] > a[j]
    if (a.size() < 2) return 0;
    auto mid = a.begin() + a.size() / 2;
    vector<ll> l(a.begin(), mid), r(mid, a.end());
    ll c = inversions(l) + inversions(r);
    sort(l.begin(), l.end()); sort(r.begin(), r.end());
    size_t p = 0;
    for (ll x : l) { while (p < r.size() && r[p] < x) p++; c += p; }
    return c;
}
```
This is also the number of adjacent swaps needed to sort the array.

## Comparator
Must give `false` for equal elements. `<=` in a comparator can crash `sort`.
