# XOR Problem
[2271C](https://codeforces.com/problemset/problem/2271/C) | Rating: 1400 | Status: solved

> [!IMPORTANT]
> **Main object:** don't make the array, make its prefix XOR. A subarray has XOR 0 when two prefix XORs are equal, so it becomes "how many times does each value appear".

<!-- used:start -->
**Used in**
- [Bitwise / XOR](../Topics/Bitwise/XOR/Questions.md#work-on-the-prefix-xor-not-on-the-array): Work on the prefix XOR, not on the array
- [Problem Solving / Change of Representation](../Topics/Problem-Solving/Change-of-Representation/Questions.md#prefix-xor-makes-a-subarray-two-values): Prefix XOR makes a subarray two values
<!-- used:end -->

## Statement
Beauty of an array = (its length) - (number of subarrays with XOR 0). Elements must be from 0 to n. Among the arrays with maximum beauty, print one with the maximum length.

sum of n<=2e5

## How to identify
"Subarrays with XOR 0" is about prefix XOR: `pref[l-1]==pref[r]`

## Full logic
1. Let pref be the prefix XOR array, with an extra 0 at the start. XOR of l to r is 0 when `pref[l-1]==pref[r]`.
2. Add elements one by one and see how the beauty changes. Length always gives +1.
    - pref value is new: 0 new subarrays, beauty +1
    - pref value came once before: 1 new subarray, beauty +0
    - pref value came twice or more: beauty goes down
3. So maximum beauty needs all the possible values, and maximum length needs every value exactly **twice**.
4. Possible values: let p2 be the smallest power of 2 bigger than n. All elements are <p2, so XORs are also <p2. Values are 0 to p2-1.
5. Now order them. Two neighbours in pref give the element `pref[i]^pref[i-1]`, which must be <=n. Let q2=p2/2, the biggest power of 2 which is <=n.
    - values 1 to q2-1 don't have the highest bit, so XOR between them is <q2
    - values q2 to p2-1 all have the highest bit, it cancels, so XOR between them is <q2
    - the only danger is going from the first group to the second one. Go through 0: `0^q2=q2<=n`
6. So the order is: `(0)`, 1..q2-1, 1..q2-1, 0, q2..p2-1, q2..p2-1. The first (0) is the extra one at the start.
7. The elements are the XOR of neighbours. Length = 2*p2-1.

**Example:** n=2, so p2=4 and q2=2. pref = (0) 1 1 0 2 3 2 3, and the array is 1 0 1 2 1 1 1.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/157590): same idea. It places the values as 0..x-1 going up and then down, then x..2x-1 up and down.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(){
    long long n;cin>>n;
    ll p2=1,q2=1;
    while(p2<=n){
        p2*=2;
        if(2*q2<=n){
            q2*=2;
        }
    }
    vector<ll>pref;
    for(int i=1;i<q2;i++){
        pref.push_back(i);
    }
    for(int i=1;i<q2;i++){
        pref.push_back(i);
    }
    pref.push_back(0);
    for(int i=q2;i<p2;i++){
        pref.push_back(i);
    }
    for(int i=q2;i<p2;i++){
        pref.push_back(i);
    }
    cout<<pref.size()<<endl;
    cout<<pref[0]<<' ';
    for(int i=1;i<pref.size();i++){
        cout<<(pref[i]^pref[i-1])<<' ';
    }
    cout<<endl;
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
