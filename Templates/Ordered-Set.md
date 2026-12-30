# Ordered Set

```cpp
typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key
```

- `*s.find_by_order(k)` : kth element, starts from 0
- `s.order_of_key(x)` : number of elements smaller than x
- `(ll)s.size()-(ll)s.order_of_key(x)` : number of elements greater than or equal to x
- for repeated elements change `less` to `less_equal`. Then `find` doesn't work and lower_bound and upper_bound interchange
- erase one element: `s.erase(s.lower_bound(x))` for less, `s.erase(s.upper_bound(x))` for less_equal
