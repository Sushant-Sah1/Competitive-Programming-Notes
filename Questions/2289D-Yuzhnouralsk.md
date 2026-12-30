# Problem from Yuzhnouralsk
[2289D](https://codeforces.com/problemset/problem/2289/D) | Rating: 1700 | Status: solved

> [!IMPORTANT]
> **Main object:** the operation looks strange on the array. On the prefix sums it only **swaps two neighbours**. So the question is just sorting with adjacent swaps.

<!-- used:start -->
**Used in**
- [Stack and Set / Ordered Set](../Topics/Stack-and-Set/Ordered-Set/Questions.md#count-the-bigger-ones-before): Count the bigger ones before
- [Stack and Set / Inversion Count](../Topics/Stack-and-Set/Inversion-Count/Questions.md#least-adjacent-swaps): Least adjacent swaps
- [Problem Solving / Change of Representation](../Topics/Problem-Solving/Change-of-Representation/Questions.md#prefix-sums-make-the-operation-a-swap): Prefix sums make the operation a swap
<!-- used:end -->

## Statement
Operation on i>=2: add a[i] to a[i-1], add a[i] to a[i+1] (if it exists), and make a[i] = -a[i]. Find the least number of operations to make all the elements >=0, or -1.

n<=2e5

## How to identify
- the operation adds the same value on both sides and makes itself negative, so the total stays the same. When the total or the sums are kept, look at the prefix sums

## Full logic
1. Take prefix sums. Before: P(i-2), P(i-1), P(i), P(i+1).
2. After the operation on i:
    - new P(i-1) = P(i-2)+a[i-1]+a[i] = old P(i)
    - new P(i) = old P(i)-a[i] = old P(i-1)
    - new P(i+1) = the same as before
3. So the operation = **swap P(i-1) and P(i)**.
4. All a[i]>=0 means: P(1)>=0 and the prefix sums are non-decreasing. So sort them with adjacent swaps.
5. The values themselves never change. If any prefix sum is negative, it will come first and make a[1] negative. So -1.
6. Otherwise the least number of adjacent swaps to sort = **number of inversions**.
7. Count with an ordered set: for each P, how many of the earlier ones are bigger. It must have `less_equal`, because the same prefix sum can come many times.

**Example:** 5 -3 -2 4. Prefix sums 5 2 0 4. Inversions: (5,2) (5,0) (5,4) (2,0) = 4.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/159066): same.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less_equal<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(){
    ll n;cin>>n;
    vector<ll>a,pref;
    ll sum=0;
    bool tr=false;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
        sum+=x;
        if(sum<0){
            tr=true;
        }
        pref.push_back(sum);
    }
    if(tr){
        cout<<-1<<endl;
        return;
    }
    pbds st;
    ll numberofinversions=0;
    for(auto i:pref){
        st.insert(i);
        auto it=st.lower_bound(i);
        if(it!=st.end()){
            ll x=*st.lower_bound(i);
            ll indx=st.order_of_key(x);
            numberofinversions+=((ll)st.size()-indx);
        }
    }
    cout<<numberofinversions<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/dev/cp/input.txt", "r", stdin);
       freopen("C:/dev/cp/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    long long k;
    cin>>k;
    for(int i=0;i<k;i++){
        f();
    }
}
```
</details>
