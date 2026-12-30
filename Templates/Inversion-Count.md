# Inversion Count

Minimum adjacent swaps to sort an array = number of inversions.

Uses [ordered set](Ordered-Set.md) with `less_equal`, so repeated elements also work.

```cpp
ll inversions(vector<ll>&a){
    pbds st;
    ll ans=0;
    for(auto i:a){
        ans+=((ll)st.size()-(ll)st.order_of_key(i+1));
        st.insert(i);
    }
    return ans;
}
```

Fixed: the old one used `less`, which drops repeated elements.
