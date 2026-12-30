# Attribute Checks
[2025D](https://codeforces.com/problemset/problem/2025/D) | Rating: 1800 | Status: solved

> [!IMPORTANT]
> **Main object:** points of intelligence is the state. Strength is not needed separately, it is (points got till now)-(intelligence).

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#best-answer-for-each-value-of-the-second-thing): Best answer for each value of the second thing
<!-- used:end -->

## Statement
Records come in order. 0 means you get one point, put it in Strength or Intelligence. r>0 is an Intelligence check, passed if it is >=r. r<0 is a Strength check, passed if it is >=|r|. Find the max checks passed.

m points (m<=5000), n<=2e6 records

## How to identify
- m is small and n is big, so the dp must be on the points and not on the records
- one value (intelligence) decides the other, so one side of the dp is enough

## Full logic
1. dp[c][j] = max checks passed when c points are received and j of them are in intelligence. Strength is c-j.
2. Nothing changes between two zeros. So take **all the checks between two zeros together**, separately for intelligence (vi) and strength (vs).
3. For a given c and j:
    - intelligence checks passed = how many values in vi are <=j
    - strength checks passed = how many values in vs are <=c-j
    - sort both, then `upper_bound` gives the count
4. The c-th point went to intelligence or to strength: `dp[c][j]=max(dp[c-1][j-1],dp[c-1][j])+ci+cs`.
5. Checks before the first zero always fail, so start from the first zero.
6. Answer = max of dp[m][j].

TC = O(n log n + m*m*log n)

**Example:** 0 0 1 0 2 -3 -2 -2 1. Use 1 point for intelligence and 2 for strength. Passed: 1, -2, -2, 1. Answer 4.

## What went wrong
**9 TLEs** using map to count how many checks have each value. The logic was the same. Sorted vectors with upper_bound passed.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/135126): same dp. A check r>0 is "add 1 to all j>=r", so it uses a difference array in place of sorting. Then it is O(m*m+n).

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
    long long m;cin>>m;
    vector<long long>a;
    long long indx=-1;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        a.push_back(x);
        if(indx==-1 && a[i]==0){
            indx=i;
        }
    }
    vector<vector<long long>>dp(m+1,vector<long long>(m+1,-1e9));
    dp[0][0]=0;
    long long c=1;
    vector<long long>vs,vi;
    while(indx<n){
        indx++;
        while(indx<n){
            if(a[indx]<0){
                vs.push_back(-a[indx]);
            }else if(a[indx]>0){
                vi.push_back(a[indx]);
            }else{
                break;
            }
            indx++;
        }
        sort(vs.begin(),vs.end());
        sort(vi.begin(),vi.end());
        for(int j=0;j<=c;j++){
            long long ci=upper_bound(vi.begin(),vi.end(),j)-vi.begin();
            long long cs=upper_bound(vs.begin(),vs.end(),c-j)-vs.begin();
            if(j-1>=0){
                dp[c][j]=max(dp[c][j],dp[c-1][j-1]+ci+cs);
            }
            dp[c][j]=max(dp[c][j],dp[c-1][j]+ci+cs);
        }
        vs.clear();
        vi.clear();
        c++;
    }
    long long ans=-1e9;
    for(int i=0;i<=m;i++){
        ans=max(ans,dp[m][i]);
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
