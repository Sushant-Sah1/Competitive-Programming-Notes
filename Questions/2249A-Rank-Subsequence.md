# Rank Subsequence
[2249A](https://codeforces.com/problemset/problem/2249/A) | Rating: 1300 | Status: solved

> [!IMPORTANT]
> **Main object:** rank from the right depends on the final length. So fix the final length first, then everything is known.

<!-- used:start -->
**Used in**
- [Subarrays / Subsequences](../Topics/Subarrays/Subsequences/Questions.md#fix-what-we-dont-know-yet): Fix what we don't know yet
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#fix-the-final-answer-first): Fix the final answer first
<!-- used:end -->

## Statement
Keep some elements. If element i becomes the j-th of m kept, then j must not be in [l,r] and m-j+1 must not be in [u,v]. Find the max m.

n<=5000 in total

## How to identify
- the condition needs the final length, which we don't know while building. When the answer itself is needed in the condition, loop over it.

## Full logic
1. Fix the final length j. Now go from left to right.
2. If x elements are already kept, then this element would be number x+1 from the left and j-x from the right. Both can be checked now.
3. If it is allowed, take it. Taking earlier is never worse, because it leaves more elements for the next places.
4. dp[i][j] = max elements kept from the first i, if the final length is j.
    - not take: dp[i-1][j]
    - take as number x+1 where x=dp[i-1][j], if x<j and both the ranks are allowed
    - take as the first one
5. Length j is possible if dp[n][j]==j. The answer is the biggest such j.

TC = O(n*n)

**Example:** 2 elements, (2 2 1 1) and (1 1 2 2). For length 2: element 1 has left 1 and right 2, allowed. Element 2 has left 2 and right 1, allowed. So 2. Length 1 isn't possible here, so we can't binary search on the length.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/155516): same, written as a greedy loop for each length. Proof: if a valid answer uses a later element at some place, replace it with the earliest allowed one, and the order still holds.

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
    vector<pair<ll,ll>>leftl={{0,0}},rightl={{0,0}};
    for(int i=0;i<n;i++){
        ll l;cin>>l;
        ll r;cin>>r;
        ll u;cin>>u;
        ll v;cin>>v;
        leftl.push_back({l,r});
        rightl.push_back({u,v});
    }
    vector<vector<ll>>dp(n+1,vector<ll>(n+1,LLONG_MIN));
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if(((1<leftl[i].first) || (1>leftl[i].second)) && (((j)<rightl[i].first) || ((j)>rightl[i].second))){
                dp[i][j]=max(dp[i][j],1ll);
            }
        }
        if(i>1){
            // take prev
            for(int j=1;j<=n;j++){
                dp[i][j]=max(dp[i][j],dp[i-1][j]);
            }
            // add to existing
            for(int j=1;j<=n;j++){
                if(dp[i-1][j]<j && dp[i-1][j]!=LLONG_MIN){
                    ll x=dp[i-1][j];
                    if((((x+1)<leftl[i].first) || ((x+1)>leftl[i].second)) && (((j-x)<rightl[i].first) || ((j-x)>rightl[i].second))){
                        dp[i][j]=max(dp[i][j],x+1);
                    }
                }
            }
        }
    }
    ll ans=0;
    for(ll i=1;i<=n;i++){
        for(ll j=1;j<=n;j++){
            if(dp[i][j]==j){
                ans=max(ans,j);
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
