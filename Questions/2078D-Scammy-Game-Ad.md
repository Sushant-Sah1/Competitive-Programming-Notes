# Scammy Game Ad
[2078D](https://codeforces.com/problemset/problem/2078/D) | Rating: 1800 | Status: solved

> [!IMPORTANT]
> **Main object:** all the new people of a gate should go to the same lane. So there are only 2 cases for each gate.

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#all-of-it-goes-to-one-side): All of it goes to one side
<!-- used:end -->

## Statement
2 lanes with 1 person each, n pairs of gates. A gate is `+ a` (gives a people) or `x a` (gives (a-1) times the people in that lane). New people can be put in any lane, but old people can't move. Find the max total at the end.

n<=30

## Full logic
1. One person in the left lane becomes some fixed number at the end, and same for the right lane. So at each moment one lane is better (or equal), and all the new people should go there. No need to split them.
2. dp[i][0] = {left,right} when all the new people of gate i went to the left. dp[i][1] = same but to the right.
3. From dp[i-1][0] and dp[i-1][1]: find c = new people from both gates, then make {x+c,y} and {x,y+c}.
4. Two options can come for the same state. Keep the one with more people in the lane which got them. If equal, the one with more in the other lane.
5. Answer = max of (left+right) of the two at the end.

**Example:** (+4, x2), (x3, x3), (+7, +4). Start 1 1. Gate 1 gives 4+1=5. Put it in any lane, 6 and 1. Gate 2 gives 12+2=14, gate 3 gives 11. Total 2+5+14+11=32.

## What went wrong
Tried to decide the lane directly by looking at the next gate, and the cases kept increasing (+ +, x +, + x, x x with equal, x x with different). It became too complex. Keeping both options and taking the best at the end removes all the cases.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/140505): goes from the back. L[i] = how many people one person in the left lane becomes from gate i till the end. `+` : L[i]=L[i+1]. `x a` : L[i]=L[i+1]+(a-1)*max(L[i+1],R[i+1]). Then every `+ a` gives a*max(L,R). This is easier to prove.

<details><summary><b>Code</b> (your accepted logic. The outer loop over older gates is removed, its result was always replaced by the last gate)</summary>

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
    vector<pair<ll,ll>>count;
    vector<pair<char,char>>sign;
    for(int i=0;i<n;i++){
        char as;cin>>as;
        ll ac;cin>>ac;
        char bs;cin>>bs;
        ll bc;cin>>bc;
        count.push_back({ac,bc});
        sign.push_back({as,bs});
    }
    // dp[i][0] -> {left,right} when all the new people of gate i went to left, dp[i][1] -> to right
    vector<vector<pair<ll,ll>>>dp(n+1,vector<pair<ll,ll>>(2,{LLONG_MIN,LLONG_MIN}));
    dp[0]={{1,1},{1,1}};
    for(int i=1;i<=n;i++){
        for(int k=0;k<2;k++){
            auto [x,y]=dp[i-1][k];
            ll c=0;
            if(sign[i-1].first=='x'){
                c+=(count[i-1].first-1)*x;
            }else{
                c+=count[i-1].first;
            }
            if(sign[i-1].second=='x'){
                c+=(count[i-1].second-1)*y;
            }else{
                c+=count[i-1].second;
            }
            // all c go to left
            if(dp[i][0].first<x+c || (dp[i][0].first==x+c && dp[i][0].second<y)){
                dp[i][0]={x+c,y};
            }
            // all c go to right
            if(dp[i][1].second<y+c || (dp[i][1].second==y+c && dp[i][1].first<x)){
                dp[i][1]={x,y+c};
            }
        }
    }
    cout<<max(dp[n][0].first+dp[n][0].second,dp[n][1].first+dp[n][1].second)<<endl;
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
