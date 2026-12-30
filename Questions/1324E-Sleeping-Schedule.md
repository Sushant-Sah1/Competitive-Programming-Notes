# Sleeping Schedule
[1324E](https://codeforces.com/problemset/problem/1324/E) | Rating: 1700 | Status: solved

> [!IMPORTANT]
> **Main object:** only the hour of the day matters, and there are only h of them. dp on the current hour.

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#best-answer-for-each-value-of-the-second-thing): Best answer for each value of the second thing
<!-- used:end -->

## Statement
A day has h hours, start at hour 0. Before the i-th sleep, he can go after a[i] or a[i]-1 hours. A sleep is good if the hour is between l and r. A sleep takes exactly one full day. Find the max good sleeps.

n, h<=2000

## Full logic
1. Sleep takes a full day, so the hour after waking up is the same. So only the hour matters, not the day.
2. dp[t] = max good sleeps till now if the current hour is t. -1 means this hour can't happen. dp[0]=0.
3. For each a[i], from every possible t:
    - go to (t+a[i])%h
    - go to (t+a[i]-1)%h
    - add 1 if the new hour is in [l,r]
4. Make a new array `tdp` for each i, so that old and new values don't mix.
5. Answer = max of dp at the end. TC = O(n*h).

**Example:** h=24, good hours 21 to 23, a = 16 17 14 20 20 11 22. Hours: 15, 7, 21, 16, 12, 23, 21. 3 of them are good.

## What went wrong
**WA:** wrote `tdp[newv]=dp[t]+1` directly. Two different old hours can reach the same new hour, so the second one replaced a better value. `max` is needed: `tdp[newv]=max(tdp[newv],dp[t]+1)`.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/74714): the state there is how many times he slept 1 hour early. The hour is then (sum-j)%h. Also O(n*n).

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
    ll h;cin>>h;
    ll l;cin>>l;
    ll r;cin>>r;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    vector<ll>dp(h,-1);
    dp[0]=0;
    for(int i=0;i<n;i++){
        vector<ll>tdp(h+1,-1);
        ll val=a[i];
        for(int i=0;i<h;i++){
            if(dp[i]!=-1){
                ll newv=((val+i)%(h));
                if(newv>=l && newv<=r){
                    tdp[newv]=max(tdp[newv],1+dp[i]);
                }else{
                    tdp[newv]=max(tdp[newv],dp[i]);
                }
            }
        }
        val--;
        for(int i=0;i<h;i++){
            if(dp[i]!=-1){
                ll newv=((val+i)%(h));
                if(newv>=l && newv<=r){
                    tdp[newv]=max(tdp[newv],1+dp[i]);
                }else{
                    tdp[newv]=max(tdp[newv],dp[i]);
                }
            }
        }
        dp=tdp;
    }
    ll ans=0;
    for(auto i:dp){
        ans=max(ans,i);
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
    f();
}
```
</details>
