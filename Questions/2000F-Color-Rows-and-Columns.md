# Color Rows and Columns
[2000F](https://codeforces.com/problemset/problem/2000/F) | Rating: 1900 | Status: solved

> [!IMPORTANT]
> **Main object:** each rectangle gives a list of choices (p points for c cost) and you pick one choice from it. This is knapsack where one item has many options.

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#when-greedy-cant-choose): When greedy can't choose
- [DP / Knapsack](../Topics/DP/Knapsack/Questions.md#one-item-has-many-options-pick-only-one): One item has many options, pick only one
<!-- used:end -->

## Statement
n rectangles. Coloring one cell costs 1. Each fully colored row or column gives 1 point. Find the minimum cost to get at least k points, or -1.

n<=1000, k<=100, sides<=100

## How to identify
- greedy fails: we can't say which rectangle to take from first, because the cost of the next point changes as the rectangle gets smaller
- k is small (100), so points can be a dp state

## Full logic
1. **One rectangle:** always color a line along the smaller side, as it has the least cells. Then the longer side reduces by 1, so check again which side is smaller. This gives the least cost for 1 point, 2 points, 3 points and so on.

   ![order of coloring](../images/2000F-1.png)

2. **Last cell:** when only 1 cell is left, coloring it finishes a row and also a column. So it gives 1 point for cost 1, and then 1 more point for cost 0.
3. **All rectangles:** dp[j] = minimum cost for j points using the rectangles till now. For each rectangle, for each option (pa points, c cost): `cur[j+pa]=min(cur[j+pa],c+dp[j])`
4. `cur` is a copy of dp. We read from the old dp and write in cur, so only one option of a rectangle is used.
5. Answer is dp[k], or -1 if it can't be reached.

**Why dp[k] is enough for "at least k":** more points never cost less. The only free point is the last one of a full rectangle, and the option with 1 point less has the same cost.

**Example:** 6x3 and k=4. Smaller side is 3, so cost is 3+3+3+3 = 12.

## What went wrong
- read the question wrong, it asks for **at least** k
- WA on test 2: the last cell was added only as "2 points for cost 1". The option of 1 point for cost 1 was missing, so for example one 1x1 rectangle with k=1 printed -1.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/132689): same idea.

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
    ll k;cin>>k;
    vector<pair<ll,ll>>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        ll y;cin>>y;
        a.push_back({x,y});
    }
    vector<ll>dp(k+1,1e11);
    dp[0]=0;
    for(auto i:a){
        ll mini=min(i.first,i.second),maxi=max(i.first,i.second);
        ll pa=0,c=0;
        vector<ll>cur=dp;
        while(maxi!=0){
            pa++;
            c+=mini;
            for(int j=0;j<=k;j++){
                if(j+pa<=k){
                    cur[j+pa]=min(cur[j+pa],c+dp[j]);
                }
            }
            maxi--;
            if(maxi<mini){
                swap(maxi,mini);
            }
        }
        dp=cur;
    }
    if(dp[k]==1e11){
        cout<<-1<<endl;
    }else{
        cout<<dp[k]<<endl;
    }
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
