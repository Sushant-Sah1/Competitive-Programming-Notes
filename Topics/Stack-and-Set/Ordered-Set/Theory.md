# Ordered Set

[Questions for this](Questions.md) | [Home](../../../README.md)

## Normal set first
| Need | Write | |
|---|---|---|
| first >=x | `st.lower_bound(x)` | O(log n) |
| first >x | `st.upper_bound(x)` | O(log n) |
| biggest one <x | `lower_bound(x)`, then one step back | O(log n) |
| biggest one <=x | `upper_bound(x)`, then one step back | O(log n) |

```cpp
auto it=st.lower_bound(x);
if(it!=st.begin()){
    it--;
    cout<<*it<<endl;      // biggest one smaller than x
}else{
    cout<<"none"<<endl;
}
```
**Use case:** st = 1 4 9. For x=4 or x=3 it gives 1, for x=10 it gives 9, for x=1 there is none.

- use the set's own function. `lower_bound(st.begin(),st.end(),x)` is **O(n)** on a set, because it can't jump to the middle, it goes one by one
- `it-1` doesn't compile on a set. Use `it--`, and check `it!=st.begin()` before it
- `distance(st.begin(),it)` gives the index, but it also goes one by one, so O(n). If the index is needed many times, use an ordered set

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
