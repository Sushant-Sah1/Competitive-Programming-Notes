# Mukhammadali and the Smooth Array
[2167G](https://codeforces.com/problemset/problem/2167/G) | Rating: 1600 | Status: solved

> [!IMPORTANT]
> **Main object:** think of the elements which **stay**. They must be a non-decreasing subsequence, so this is LIS with cost in place of length.

<!-- used:start -->
**Used in**
- [DP / Longest Increasing Subsequence](../Topics/DP/LIS/Questions.md#the-ones-that-stay-form-the-lis): The ones that stay form the LIS
<!-- used:end -->

## Statement
Changing a[i] to any number costs c[i]. Find the least cost to make the array non-decreasing.

n<=8000

## Full logic
1. Elements which are not changed must already be non-decreasing.
2. If they are, everything between two of them can always be changed to fit (just copy the left one). So any non-decreasing subsequence can stay.
3. Least cost = change everything except a subsequence of the biggest cost.
4. The code counts the cost directly, by fixing one element i which stays:
    - dpb[i] = least cost to fix everything before i. Go left from i, `sum` = cost of the elements passed till now. If a[j]<=a[i] then j can be the previous one that stays: `sum+dpb[j]`. If nobody before it stays, it is the full sum.
    - dpf[i] = same thing for everything after i
5. Answer = min of dpb[i]+dpf[i]. TC = O(n^2) which is 6.4e7, fine.

**Example:** a = 3 1 2, c = 100 1 1. Keeping 3 costs 1+1=2. Keeping 1 and 2 costs 100. Answer 2.

## What went wrong
First version used a map inside the n^2 loop and got TLE. With n=8000 the inner loop has to be only simple operations.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/147869): dp[i] = biggest cost of a kept subsequence ending at i = c[i]+max(dp[j]) with a[j]<=a[i]. Answer = total cost - best dp. Shorter, as only one dp is needed.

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
    vector<ll>a,c;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        c.push_back(x);
    }
    vector<ll>dpb(n,LLONG_MAX),dpf(n,LLONG_MAX);
    for(int i=0;i<n;i++){
        ll sum=0;
        for(int j=i-1;j>=0;j--){
            if(a[j]<=a[i]){
                dpb[i]=min(dpb[i],sum+dpb[j]);
                sum+=c[j];
            }else{
                sum+=c[j];
            }
        }
        dpb[i]=min(dpb[i],sum);
    }
    for(int i=n-1;i>=0;i--){
        ll sum=0;
        for(int j=i+1;j<n;j++){
            if(a[j]>=a[i]){
                dpf[i]=min(dpf[i],sum+dpf[j]);
                sum+=c[j];
            }else{
                sum+=c[j];
            }
        }
        dpf[i]=min(dpf[i],sum);
    }
    ll ans=LLONG_MAX;
    for(int i=0;i<n;i++){
        ans=min(ans,dpb[i]+dpf[i]);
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
