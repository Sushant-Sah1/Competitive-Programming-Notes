# Total Matching Pairs
[Group contest 696453 D](https://codeforces.com/group/NpnwJNnkjM/contest/696453/problem/D) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** not "how many pairs are in this window", but "in how many windows is this pair".

<!-- used:start -->
**Used in**
- [Subarrays / Counting Over All Subarrays](../Topics/Subarrays/Counting-Subarrays/Questions.md#count-for-each-element-how-many-subarrays-it-is-in): Count for each element how many subarrays it is in
<!-- used:end -->

## Statement
Score of a window = number of pairs i<j with equal values. Find the sum of the scores of all the windows.

n<=1e5

## Full logic
1. Take one pair (i,j) with a[i]==a[j]. A window contains both if it starts at or before i, and ends at or after j.
2. Starts: i+1 choices. Ends: n-j choices. So it is in **(i+1)*(n-j)** windows (0 indexed).

    ![one pair in 1 2 1 1](../images/696453D-1.png)

3. Trying all the pairs is n^2. For a fixed j, all the earlier i with the same value are multiplied with the same (n-j). So we only need the **sum of (i+1)** for this value.
4. Keep this sum in a map: `ans+=mp[a[j]]*(n-j)` and then `mp[a[j]]+=(j+1)`.

**Example:** 1 2 1 1. j=2: 1*2=2. j=3: (1+3)*1=4. Total 6.

It is the same thinking as expected value: go piece by piece and not window by window.

<details><summary><b>Code</b> (your code, passes the samples)</summary>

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
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    map<ll,ll>mp;
    ll ans=0;
    for(int i=0;i<n;i++){
        ans+=(mp[a[i]]*(n-i));
        mp[a[i]]+=(i+1);
    }
    cout<<ans<<endl;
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
