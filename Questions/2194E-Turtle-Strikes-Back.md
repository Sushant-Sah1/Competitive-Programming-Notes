# The Turtle Strikes Back
[2194E](https://codeforces.com/problemset/problem/2194/E) | Rating: 2000 | Status: solved

> [!IMPORTANT]
> **Main object:** the grid changes with each choice. So for each cell find two things: best path through it, and best path which avoids it.

<!-- used:start -->
**Used in**
- [DP / DP on Grids](../Topics/DP/Grid/Questions.md#the-grid-changes-with-a-choice): The grid changes with a choice
<!-- used:end -->

## Statement
Raphael chooses one cell and its value becomes negative (a to -a). Then Michelangelo takes the best path from the top left to the bottom right (only right or down). Find the least value which Raphael can force.

n*m<=1e6

## How to identify
- the path is chosen **after** the cell is changed, so one dp for "used or not used" doesn't work
- trying every cell with a new dp is n^2*m^2. But only one cell changes, so most of it can be calculated before

## Full logic
1. forward[i][j] = best path from the start to (i,j). backward[i][j] = best path from (i,j) to the end.
2. Best path **through** (i,j) = forward+backward-a[i][j] (it is counted twice). Call it P[i][j].
3. Say the sauce is on (i,j). Michelangelo has 2 options:
    - **go through it:** P[i][j]-2*a[i][j], as a becomes -a
    - **avoid it:** then the path passes on the right-up side or on the left-down side

![path through or around the cell](../images/2194E-1.jpg)

4. **Avoiding:** the path must pass one of the circled regions. Any path which avoids (i,j) has a cell in the region above and right (row<i and column>j) or below and left (row>i and column<j).
5. Every path through a cell of these regions can never touch (i,j), as we only go right or down. So their P is not affected.
6. tr[i][j] = max of P over the whole region above and right including itself, found like a prefix max. bl is the same for below and left.
7. For each cell: `max(tr[i-1][j+1],bl[i+1][j-1],P[i][j]-2*a[i][j])`. Raphael takes the min over all cells.
8. TC = O(n*m).

**Example (first sample):** the best path is 11. Sauce on the 6: through it is 11-12=-1, around it is 3. So 3.

## What went wrong
WA on test 2: used one dp with "sauce used or not". It is wrong because Michelangelo chooses the path after seeing the sauce, so he can go around.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/150940): same. It also says that only a cell on one fixed best path is worth it, otherwise he just takes that path.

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
    ll m;cin>>m;
    vector<vector<ll>>grid(n,vector<ll>(m));
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            ll x;cin>>x;
            grid[i][j]=x;
        }
    }
    vector<vector<ll>>forward=grid,backward=grid,tr=grid,bl=grid,sauce=grid;
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            if(i==0 && j==0){
                continue;
            }else if(i==0){
                forward[i][j]+=forward[i][j-1];
            }else if(j==0){
                forward[i][j]+=forward[i-1][j];
            }else{
                forward[i][j]+=max(forward[i-1][j],forward[i][j-1]);
            }
        }
    }
    for(int i=n-1;i>=0;i--){
        for(int j=m-1;j>=0;j--){
            if(i==n-1 && j==m-1){
                continue;
            }else if(i==n-1){
                backward[i][j]+=backward[i][j+1];
            }else if(j==m-1){
                backward[i][j]+=backward[i+1][j];
            }else{
                backward[i][j]+=max(backward[i+1][j],backward[i][j+1]);
            }
        }
    }
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            bl[i][j]=forward[i][j]+backward[i][j]-grid[i][j];
            tr[i][j]=forward[i][j]+backward[i][j]-grid[i][j];
            sauce[i][j]=forward[i][j]+backward[i][j]-grid[i][j];
        }
    }
    for(int i=0;i<n;i++){
        for(int j=m-1;j>=0;j--){
            if(i==0 && j==m-1){
                continue;
            }else if(i==0){
                tr[i][j]=max(tr[i][j],tr[i][j+1]);
            }else if(j==m-1){
                tr[i][j]=max(tr[i][j],tr[i-1][j]);
            }else{
                tr[i][j]=max(tr[i][j],max(tr[i-1][j],tr[i][j+1]));
            }
        }
    }
    for(int i=n-1;i>=0;i--){
        for(int j=0;j<m;j++){
            if(i==n-1 && j==0){
                continue;
            }else if(i==n-1){
                bl[i][j]=max(bl[i][j],bl[i][j-1]);
            }else if(j==0){
                bl[i][j]=max(bl[i][j],bl[i+1][j]);
            }else{
                bl[i][j]=max(bl[i][j],max(bl[i+1][j],bl[i][j-1]));
            }
        }
    }
    ll ans=LLONG_MAX;
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            ll blv=LLONG_MIN,trv=LLONG_MIN;
            if(j+1<m && i-1>=0){
                trv=tr[i-1][j+1];
            }
            if(j-1>=0 && i+1<n){
                blv=bl[i+1][j-1];
            }
            ans=min(ans,max(max(blv,trv),sauce[i][j]-2*grid[i][j]));
        }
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
