# Set and Map

[Home](../../../README.md)

## Which one to use
| | Keeps | Sorted? | One operation |
|---|---|---|---|
| `set` | each value once | yes | O(log n) |
| `multiset` | copies also | yes | O(log n) |
| `map` | key and its value | yes, by key | O(log n) |
| `unordered_map` | key and its value | no | O(1) mostly, but can become O(n) |
| `priority_queue` | everything, but only the top can be seen | only the top | O(log n) |
| [ordered set](../Ordered-Set/Theory.md) | like a set | yes, and knows the **index** | O(log n), but slower |

## Set
```cpp
set<ll>st;
st.insert(4);
st.erase(4);
if(st.find(4)!=st.end()){
    cout<<"found"<<endl;
}
```

## Neighbours of a value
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

## Map
Mostly for counting.
```cpp
map<ll,ll>mp;
for(auto i:a){
    mp[i]++;
}
for(auto i:mp){
    cout<<i.first<<' '<<i.second<<endl;   // value, count
}
```
**Use case:** a = 5 2 5. It prints 2 1, then 5 2 (sorted by key).

## Keep in mind
- use the set's own function. `lower_bound(st.begin(),st.end(),x)` is **O(n)** on a set, because it can't jump to the middle, it goes one by one
- `it-1` doesn't compile on a set. Use `it--`, and check `it!=st.begin()` before it
- `distance(st.begin(),it)` gives the index, but it also goes one by one, so O(n). If the index is needed many times, use an [ordered set](../Ordered-Set/Theory.md)
- in a multiset `st.erase(x)` removes **all** the copies. For only one: `st.erase(st.find(x))`, when x is in it
- `mp[x]` adds x with value 0 if it wasn't there. To only check, use `mp.find(x)!=mp.end()`
