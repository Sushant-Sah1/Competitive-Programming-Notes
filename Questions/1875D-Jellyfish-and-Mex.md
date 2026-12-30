# Jellyfish and Mex
[1875D](https://codeforces.com/problemset/problem/1875/D) | Rating: 1600 | Status: solved

> [!IMPORTANT]
> **Main object:** the current MEX is the state. The only useful move is to remove some value smaller than the MEX completely, then that value is the new MEX.

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#best-answer-for-each-value-of-the-second-thing): Best answer for each value of the second thing
<!-- used:end -->

## Statement
Delete the elements one by one. After each deletion add the MEX of the remaining array to m. Find the min m. (MEX = smallest non negative number which is not in the array)

n<=5000

## Full logic
1. When the MEX becomes 0, nothing more is added. So the aim is to reach there cheaply.
2. Deleting a value bigger than the MEX doesn't change it, so leave those for the end (when the MEX is 0 they are free).
3. To reduce the MEX to x, **all copies** of x must be deleted. Half done work is useless.
4. If the MEX is M and x has c copies: the first c-1 deletions add M each, the last one adds x. Cost is `M*(c-1)+x`.
5. dp[i] = min m to reach MEX = a[i]. Go from the big values to the small ones:
    - directly from the start: mex*(c-1)+a[i]
    - or after first reaching MEX = a[j], where a[j]>a[i]: dp[j]+a[j]*(c-1)+a[i]
6. Answer is dp of the smallest value (0). If there is no 0, the MEX is already 0 and the cost comes as 0. `min(mex,a[i])` handles the values above the MEX.

TC = O(n*n)

**Example:** 5 2 1 0 3 0 4 0, MEX is 6. Delete 1: adds 1 (MEX is now 1). Delete the three 0: adds 1+1+0. Total 3.

## What went wrong
**TLE** when dp was a map. A vector on the index of the sorted distinct values passed.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/120943): same dp, on the value from 0 to MEX directly.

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
    vector<pair<long long,long long>>a;
    for(auto i:mp){
        a.push_back({i.first,i.second});
    }
    sort(a.begin(),a.end());
    vector<long long>dp(a.size());
    long long mex=0;
    while(mp.find(mex)!=mp.end()){
        mex++;
    }
    for(int i=a.size()-1;i>=0;i--){
        long long cost=mex*(a[i].second-1)+min(mex,a[i].first),indx=i;
        for(int j=i+1;j<a.size();j++){
            long long prevbreak=dp[j]+min(mex,a[j].first)*(a[i].second-1)+min(min(mex,a[j].first),a[i].first);
            if(prevbreak<cost){
                cost=prevbreak;
                indx=j;
            }
        }
        if(indx==i){
            dp[i]=cost;
        }else{
            dp[i]=cost;
        }
    }
    cout<<dp[0]<<endl;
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
