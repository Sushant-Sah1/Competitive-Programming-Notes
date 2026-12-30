# Inversion Graph Coloring (Easy)
[2143D1](https://codeforces.com/problemset/problem/2143/D1) | Rating: 1800 | Status: solved

> [!IMPORTANT]
> **Main object:** good means no decreasing subsequence of length 3. To know that, keep only 2 values: the max, and the max among those which already have a bigger one before them.

<!-- used:start -->
**Used in**
- [DP / Longest Increasing Subsequence](../Topics/DP/LIS/Questions.md#no-decreasing-subsequence-of-length-3): No decreasing subsequence of length 3
<!-- used:end -->

## Statement
A sequence is good if its elements can be coloured with 2 colours, such that every inversion (bigger one before a smaller one) has different colours. Count the good subsequences, including the empty one.

n<=300, mod 1e9+7

## Full logic
1. If 3 elements are decreasing (a>b>c in order), all three need different colours. With 2 colours it is not possible. So a decreasing subsequence of length 3 is not allowed.
2. Otherwise it is always possible: one colour for elements with nothing bigger before them, and the other colour for the rest. Two elements in the rest can't be an inversion, or there would be 3 decreasing.
3. So while choosing the subsequence from left to right, we must know if the new element makes a decreasing one of length 3. Keep:
    - j = biggest element taken till now
    - k = biggest element taken which has a bigger one before it (the second one in a decreasing pair)
4. New element x:
    - x<k: it makes length 3, can't take it
    - x>=k and x<j: it becomes a second one, so k=x
    - x>=j: it becomes the new biggest, j=x
5. dp[i][j][k] = number of ways to choose from i to the end, when the chosen part before has (j,k). `dp[i]=not take + take`.
6. dp[n][..][..]=1, answer = dp[0][0][0]. TC = O(n^3), 2.7e7.

**Example:** 4 2 3 1. After taking 4: (4,0). Taking 2: (4,2). Taking 3: 3>=2 and 3<4 so (4,3). Now 1<3 can't be taken. Total 13.

## Keep in mind
k must be as big as possible for a given subsequence, because the bigger k is, the more elements it blocks. So only the max matters, not the whole list.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/146526): same two values. The hard version is the same dp with a Fenwick tree.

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
    vector<long long>a;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        a.push_back(x);
    }
    long long mod=1e9+7;
    vector<vector<vector<long long>>>dp(n+1,vector<vector<long long>>(n+1,vector<long long>(n+1,1)));
    // [....  ..|----]
    // dp[i][j][k]  ->number of subsequenes to right of i(may /may not include ),satisfying having lds of lenght 1 with highest element j and lds of lenght 2 with 2nd highest element k from left to i.
    long long ans=0;
    for(long long i=n-1;i>=0;i--){
        for(long long j=0;j<=n;j++){
            for(long long k=0;k<=n;k++){
                long long cur=0;
                // not take
                cur=(cur+dp[i+1][j][k])%mod;
                // take
                if(a[i]>=k){
                    long long x=max(j,a[i]);
                    long long y=k;
                    if(a[i]<j){
                        y=a[i];
                    }
                    cur=(cur+dp[i+1][x][y])%mod;
                }
                dp[i][j][k]=cur;
            }
        }
    }
    cout<<dp[0][0][0]<<endl;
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
