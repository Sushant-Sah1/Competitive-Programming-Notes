# Gerrymandering
[2022C](https://codeforces.com/problemset/problem/2022/C) | Rating: 1800 | Status: solved

> [!IMPORTANT]
> **Main object:** the filled part always ends in one of only 3 shapes. So dp on (column, shape of the end).

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#only-a-few-cases-are-really-possible): Only a few cases are really possible
<!-- used:end -->

## Statement
A grid of 2 rows and n columns (n is a multiple of 3), each cell votes A or J. Cut it into connected pieces of 3 cells. A piece is won by A if at least 2 of its cells are A. Find the max pieces A can win.

n<=1e5

## How to identify
- only 2 rows, so going from left to right the border can't have many shapes
- each choice only changes the last few columns

## Full logic
1. Fill from left to right. A piece of 3 cells is an L (uses 2 columns) or a straight line (uses 3 columns).
2. After some pieces, the filled part ends in one of these ways at column i:
```
0:  X     1:  O     2:  X
    X         X         O
```
X is filled till column i, O means this row is filled only till column i-1.

![the 3 shapes, blue is filled](../images/2022C-1.png)

3. dp[i][shape] = max pieces won. dp[0][0]=0. For each piece check if it has at least 2 A.
4. How to reach each shape:
    - **shape 0 from i-1:** the old end was shape 1 or 2, and one L fills the missing cell and column i
    - **shape 1 or 2 from i-2:** the old end was shape 0, and an L fills column i-1 and one cell of column i
    - **any shape from i-3:** put one straight piece in each row. The shape stays the same.
5. A straight piece in only one row leaves a gap which can be closed only by a straight one in the other row. So they always come in a pair, and these are all the cases.
6. Answer is dp[n][0].

**Example:** rows `AAA` and `AJJ`. Straight pieces give AAA (won) and AJJ (lost), so 1. Two L pieces: both cells of column 1 and the lower cell of column 2 gives A A J (won), the rest is A A J (won). So 2.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/135095): same 3 shapes, but goes forward from each state in place of looking back.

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
    vector<vector<char>>grid(2,vector<char>(n+1));
    for(int i=0;i<2;i++){
        for(int j=1;j<=n;j++){
            char x;cin>>x;
            grid[i][j]=x;
        }
    }
    vector<vector<long long>>dp(n+1,vector<long long>(3,LLONG_MIN));
    dp[0][0]=0;
    // 0-> X
    //     X
    // 1-> O
    //     X
    // 2-> X
    //     O
    for(int i=1;i<=n;i++){
        if(i-1>=0){
            long long a=(grid[0][i]=='A')+(grid[1][i]=='A')+(grid[0][i-1]=='A');
            dp[i][0]=max(dp[i][0],dp[i-1][1]+(a>1));
            a=(grid[0][i]=='A')+(grid[1][i]=='A')+(grid[1][i-1]=='A');
            dp[i][0]=max(dp[i][0],dp[i-1][2]+(a>1));
        }
        if(i-2>=0){
            long long a=(grid[0][i-1]=='A')+(grid[1][i-1]=='A')+(grid[0][i]=='A');
            dp[i][2]=max(dp[i][2],dp[i-2][0]+(a>1));
            a=(grid[0][i-1]=='A')+(grid[1][i-1]=='A')+(grid[1][i]=='A');
            dp[i][1]=max(dp[i][1],dp[i-2][0]+(a>1));
        }
        if(i-3>=0){
            long long a1=(grid[0][i]=='A')+(grid[0][i-1]=='A')+(grid[0][i-2]=='A');
            long long a2=(grid[1][i]=='A')+(grid[1][i-1]=='A')+(grid[1][i-2]=='A');
            dp[i][0]=max(dp[i][0],dp[i-3][0]+(a1>1)+(a2>1));
            a1=(grid[0][i-1]=='A')+(grid[0][i-2]=='A')+(grid[0][i-3]=='A');
            a2=(grid[1][i]=='A')+(grid[1][i-1]=='A')+(grid[1][i-2]=='A');
            dp[i][1]=max(dp[i][1],dp[i-3][1]+(a1>1)+(a2>1));
            a1=(grid[0][i]=='A')+(grid[0][i-1]=='A')+(grid[0][i-2]=='A');
            a2=(grid[1][i-1]=='A')+(grid[1][i-2]=='A')+(grid[1][i-3]=='A');
            dp[i][2]=max(dp[i][2],dp[i-3][2]+(a1>1)+(a2>1));
        }
    }
    cout<<dp[n][0]<<endl;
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
