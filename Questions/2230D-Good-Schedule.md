# Good Schedule
[2230D](https://codeforces.com/problemset/problem/2230/D) | Rating: 1700 | Status: solved

> [!IMPORTANT]
> **Main object:** dp[v] = if both are waiting for episode v now, till which day does everything stay good. Go from the last day to the first.

<!-- used:start -->
**Used in**
- [Subarrays / Counting Over All Subarrays](../Topics/Subarrays/Counting-Subarrays/Questions.md#fix-one-end): Fix one end
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#go-from-the-back-and-store-how-far-it-stays-good): Go from the back and store how far it stays good
<!-- used:end -->

## Statement
On day i, Alice's city shows episode a[i] and Bob's shows b[i]. In a segment [L,R] both start with nothing watched, and watch an episode only if it is the next one they need. A segment is good if on each day they both watch the same episode, or both watch nothing. Count the good segments.

n<=5e5

## Full logic
1. If [L,R] is good, then [L,R-1] is also good. So for each L find the furthest R. The number of segments starting at L is R-L+1.
2. Till now everything was good, so both are always waiting for the **same** episode v. That is the state.
3. Go from the last day to the first. dp[v] = furthest good day, if from day i both wait for v. In the beginning it is the last day for all v.
4. On day i:
    - a[i]==b[i]=v: whoever waits for v watches it, and then both wait for v+1. So dp[v]=dp[v+1].
    - a[i]!=b[i]: if they wait for a[i], only Alice watches, so day i is bad. dp[a[i]]=i-1. Same for b[i].
    - any other v: nothing happens on this day, no change
5. A segment starting at i waits for episode 1. So ans+=dp[1]-i+1.

TC = O(n)

**Example:** a = 1 2 1, b = 1 2 2 (days 0 to 2). Day 2: dp[1]=dp[2]=1, adds 0. Day 1: dp[2]=dp[3]=2, adds 1-1+1=1. Day 0: dp[1]=dp[2]=2, adds 3. Total 4.

## What went wrong
**Array was too small.** v+1 can be n+1, but dp had size n+1 (indexes till n). Changed the size to n+3.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/153834): same idea, but dp is on the day and it stores the next place of each episode for both of them.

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
    vector<ll>a,b;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        b.push_back(x);
    }
    ll ans=0;
    vector<ll>dp(n+3,n-1);
    for(int i=n-1;i>=0;i--){
        if(a[i]==b[i]){
            dp[a[i]]=dp[a[i]+1];
        }else{
            dp[a[i]]=i-1;
            dp[b[i]]=i-1;
        }
        ans+=(dp[1]-i+1);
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
