# Inversion Count

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Inversion = a pair i<j where a[i]>a[j], the bigger one comes first.

**The least number of adjacent swaps to sort an array = the number of inversions.** One adjacent swap changes only the order of that pair, so it can remove at most one inversion.

![inversions of 5 2 0 4](../../../images/inversions.png)

## Template
Go from left to right with an [ordered set](../Ordered-Set/Theory.md). For each element, count how many of the earlier ones are bigger.
```cpp
typedef tree<long long, null_type, less_equal<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds;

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
size = all the earlier ones, order_of_key(i+1) = the ones <=i. The rest are bigger.

**Use case:** 5 2 0 4

| x | earlier ones bigger than x | ans |
|---|---|---|
| 5 | 0 | 0 |
| 2 | 1 (5) | 1 |
| 0 | 2 (5 2) | 3 |
| 4 | 1 (5) | 4 |

**Other ways:** merge sort and fenwick tree can also count inversions in O(n log n). The ordered set is the shortest to write.

## Keep in mind
- use `less_equal`. With `less` repeated elements are lost and the count is wrong.
- equal elements are not an inversion
- it can be up to n*(n-1)/2, so long long

## Ideas and their questions
<!-- ideas:start -->
- [Least adjacent swaps](Questions.md#least-adjacent-swaps): Problem from Yuzhnouralsk
- [Expected inversions](Questions.md#expected-inversions): Zhily and Barknights
<!-- ideas:end -->
