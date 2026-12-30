# Marble Council
[2165B](https://codeforces.com/problemset/problem/2165/B) | Rating: 1900 | Status: solved

> [!IMPORTANT]
> **Main object:** find exactly which sets are possible: the total count of the chosen values must be at least the biggest count. Then it is a counting knapsack.

<!-- used:start -->
**Used in**
- [DP / Counting Ways (Knapsack)](../Topics/DP/Counting/Questions.md#each-chosen-item-can-be-used-in-many-ways): Each chosen item can be used in many ways
<!-- used:end -->

## Statement
Cut the multiset a into any number of groups. From each group take one of its modes (most frequent value). These make the multiset s. Count the different s which are possible, mod 998244353.

n<=5000

## How to identify
- count the different results, and not the ways to cut. So first find the condition for one s to be possible
- after the condition, only the sum of the chosen counts matters, so knapsack

## Full logic
1. Let cnt[v] be how many times v is in a. In s, the value v can be there 1 to cnt[v] times, if v is chosen at all.
2. **Which chosen sets of values are possible?** A value u which is not chosen can't be the mode picked anywhere, so in every group it can't be more than the chosen value of that group.
3. Take all the chosen values. In total they have S = sum of their cnt. They can cover at most S copies of u. So we need S>=cnt[u] for every u not chosen. For a chosen one it is always true.
4. So the condition is **S >= max count**. It is also enough: put 1 copy of each unchosen value next to each chosen copy.
5. It doesn't matter how many times v is in s. Any number from 1 to cnt[v] works, by joining the copies of v into fewer groups.
6. So each chosen v gives **cnt[v] ways**. Knapsack: dp[j] = ways where the chosen counts add up to j.
    - `dp[j]=dp[j]+cnt[v]*dp[j-cnt[v]]`, j from big to small as each value is used once
7. Answer = sum of dp[j] for j from max count to n. TC = O(n * different values).

**Example:** 1 2 2. cnt: 1→1, 2→2, max 2. Choose {2}: S=2, 2 ways. Choose {1,2}: S=3, 1*2=2 ways. {1} has S=1, not enough. Total 4.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/148452): same condition and the same knapsack.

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
    map<long long,long long>mp;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        mp[x]++;
    }
    vector<long long>dp(n+1,0);
    long long mod=998244353;
    dp[0]=1;
    long long maxi=1;
    for(auto i:mp){
        maxi=max(i.second,maxi);
        for(int j=n;j>=i.second;j--){
            dp[j]=(dp[j]+(i.second*dp[j-i.second])%mod)%mod;
        }
    }
    long long ans=0;
    for(int i=maxi;i<=n;i++){
        ans=(ans+dp[i])%mod;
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
