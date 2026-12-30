# Ordered Set

[Questions for this](Questions.md) | [Home](../../../README.md)

Normal set and map first: [Set and Map](../Set/Theory.md).

## What is it
A normal set can't tell "which is the 5th smallest" or "how many are smaller than x" fast. An ordered set (pbds) can, both in O(log n). Everything else works like a set.

It isn't in the normal library, so it needs these lines at the top:
```cpp
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace __gnu_pbds;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key
```

## The two extra functions
- `*st.find_by_order(k)`: the element at index k when sorted, starts from 0
- `st.order_of_key(x)`: number of elements **smaller** than x (x doesn't have to be in the set)
- so the number of elements >=x is `(ll)st.size()-(ll)st.order_of_key(x)`

**Use case:** insert 1 10 2 7. Sorted it is 1 2 7 10.

| call | result |
|---|---|
| `*st.find_by_order(0)` | 1 |
| `*st.find_by_order(2)` | 7 |
| `st.order_of_key(7)` | 2 |
| `st.order_of_key(8)` | 3 |
| `(ll)st.size()-(ll)st.order_of_key(7)` | 2 |

## Same element many times
`less` keeps only one copy of each. For many copies change it to `less_equal`. `greater` gives the reverse order.

With `less_equal` some things change:

| | less | less_equal |
|---|---|---|
| copies | one | many |
| order_of_key, find_by_order | work | work |
| find | works | **doesn't work** |
| lower_bound | first >=x | works like upper_bound (first >x) |
| upper_bound | first >x | works like lower_bound (first >=x) |
| erase one x | `st.erase(st.lower_bound(x))` | `st.erase(st.upper_bound(x))` |

## Keep in mind
- `size()` and `order_of_key` are unsigned, so convert to ll before subtracting
- it is slower than a normal set, use it only when the index is needed

## Ideas and their questions
<!-- ideas:start -->
- [Find the neighbours of a new cut](Questions.md#find-the-neighbours-of-a-new-cut): Exquisite Array
- [Count the bigger ones before](Questions.md#count-the-bigger-ones-before): Problem from Yuzhnouralsk
<!-- ideas:end -->
