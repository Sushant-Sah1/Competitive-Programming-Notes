# Median Partition
[2222C](https://codeforces.com/problemset/problem/2222/C) | Rating: 1500 | Status: solved

> [!IMPORTANT]
> **Main object:** all parts having the same median means that this median is the median of the whole array. So it is known from the start.

<!-- used:start -->
**Used in**
- [Problem Solving / Partition Problems](../Topics/Problem-Solving/Partition/Questions.md#the-whole-array-tells-the-value): The whole array tells the value
<!-- used:end -->

## Statement
n is odd. Cut the array into the most parts such that each part has odd length and all the parts have the same median.

n<5000

## Full logic
1. If every part has median m, then in every part less than half are smaller than m, and less than half are bigger. Adding all the parts, the same is true for the whole array. So **m is the median of the whole array.**
2. So we don't have to try different medians. Sort once and take the middle one.
3. **Check if a part has median m:** count less (l), equal (e), greater (g). m is in the middle if l+e>g and g+e>l. Together: `e>abs(l-g)`. And the length is odd.
4. Prefix counts of l, e, g give any part in O(1).
5. dp[i] = max parts for the first i elements. For each j<i, if dp[j] is possible and the part from j to i is good: `dp[i]=max(dp[i],1+dp[j])`.
6. dp[0]=0, answer dp[n]. The whole array is always a valid part, so there is always an answer. TC = O(n^2).

**Example:** 3 3 2 4 3. Median 3. Parts: 3 | 3 | 2 4 3. Answer 3.

## What went wrong
Used a wrong observation first. Prove the observation with one line, or test it on the samples, before coding it.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/153275): same.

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
    vector<long long>a,s;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        a.push_back(x);
        s.push_back(x);
    }
    sort(s.begin(),s.end());
    long long med=s[n/2];
    vector<vector<long long>>pref;
    long long l=0,e=0,g=0;
    pref.push_back({l,e,g});
    for(auto i:a){
        if(i<med){
            l++;
        }else if(i>med){
            g++;
        }else{
            e++;
        }
        pref.push_back({l,e,g});
    }
    vector<long long>dp(n+1,-1);
    dp[0]=0;
    l=0;e=0;g=0;
    for(int i=1;i<=n;i++){
        if(a[i-1]<med){
            l++;
        }else if(a[i-1]>med){
            g++;
        }else{
            e++;
        }
        for(int j=0;j<i;j++){
            if(dp[j]!=-1){
                long long el=l-pref[j][0];
                long long ee=e-pref[j][1];
                long long eg=g-pref[j][2];
                if(ee-abs(el-eg)>0 && (el+ee+eg)%2==1){
                    dp[i]=max(dp[i],1+dp[j]);
                }
            }
        }
    }
    cout<<dp[n]<<endl;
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
