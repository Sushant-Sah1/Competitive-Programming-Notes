# Maximum Subarray
[1796D](https://codeforces.com/problemset/problem/1796/D) | Rating: 2000 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** Kadane with one more value in the state: how many of the k elements are already used till here.

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#join-the-previous-one-or-start-new): Join the previous one or start new
<!-- used:end -->

## Statement
Add x to exactly k elements and subtract x from all the others. Do it so that the maximum subarray sum (empty is allowed, sum 0) is as big as possible.

n<=2e5, k<=20, x can be negative

## How to identify
- k is very small (20), so it can be one side of the dp
- maximum subarray, so think of Kadane: add this element to the previous subarray, or start a new one from here

## Full logic
1. dp[i][j] = max sum of a subarray **ending at i**, when j of the k elements are already used in the first i elements (inside or outside the subarray).
2. For element i there are 2 choices:
    - not one of the k: value is a[i]-x, j stays the same
    - one of the k: value is a[i]+x, j increases by 1
3. For each choice, either join the previous subarray or start new from i. That is `max(dp[j],0)+value`.
4. **Exactly k have to be placed.** After i there are n-i-1 elements left, so the remaining k-j must fit there: `(n-i-1)>=(k-j)`. Skip the states where it doesn't.
5. ans = max over all the valid dp values, and 0 for the empty subarray.
6. Row i uses only row i-1, so `dp` and `tdp` are enough. TC = O(n*k).

**Example:** a = 2 -1 2 3, k=1, x=2. Take the last two and give +2 to one of them: (2+2)+(3-2)=5. So 5.

## What went wrong
- **TLE:** for negative x, changed it to |x| and k to n-k. It is correct, but then k is not small anymore and the dp becomes n*n. Negative x works directly, no change is needed.
- **lost track of the state:** was not sure what dp[i][j] means while writing, and lost a lot of time. Write the meaning of the state before the code.
- missed that all k must be placed. If we are at the last element and none is placed, that state is not valid.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/113408): same dp, but with a flag 0/1/2 for before, inside or after the segment, in place of `max(dp,0)`.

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
    ll k;cin>>k;
    ll x;cin>>x;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    vector<ll>dp(k+1,LLONG_MIN);
    dp[0]=0;
    ll ans=0;
    for(int i=0;i<n;i++){
        vector<ll>tdp(k+1,LLONG_MIN);
        for(int j=0;j<=k;j++){
            if(dp[j]!=LLONG_MIN && (n-i-1)>=(k-j)){
                tdp[j]=max(tdp[j],max(dp[j],0LL)+(a[i]-x));
            }
        }
        for(int j=0;j<k;j++){
            if(dp[j]!=LLONG_MIN && (n-i-1)>=(k-j-1)){
                tdp[j+1]=max(tdp[j+1],max(dp[j],0LL)+(a[i]+x));
            }
        }
        dp=tdp;
        for(int j=0;j<=k;j++){
            if((n-i-1)>= (k-j)){
                ans=max(ans,dp[j]);
            }
        }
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
