# Cherry Pickup II
[LeetCode 1463](https://leetcode.com/problems/cherry-pickup-ii/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** two robots affect each other, so both positions must be in the same state. Doing one after the other is wrong.

<!-- used:start -->
**Used in**
- [DP / DP on Grids](../Topics/DP/Grid/Questions.md#two-moving-together): Two moving together
<!-- used:end -->

## Statement
One robot starts at the top left and one at the top right. Both go down one row at a time, to the same column or one left or right. A cell visited by both is counted once. Find the max cherries.

## How to identify
- best path of the first one, then best path of the second one: this greedy is wrong, because the first may take what the second needs
- both go down together, so they are always in the same row

## Full logic
1. State: row i, column j of the first, column k of the second. dp[j][k] = max cherries till this row.
2. Each one came from 3 places, so check all 9 pairs of the previous row and take the max.

    ![3 moves for each, 9 together](../images/cherry-pickup-1.png)

3. Add grid[i][j]+grid[i][k]. If j==k, add it only once.
4. -1 = this state can't be reached. Don't use it.
5. Start: dp[0][m-1]=grid[0][0]+grid[0][m-1]. Answer = max of the last row.
6. TC = O(n*m*m*9).

**Example:** 3 1 1 / 2 5 1 / 1 5 5 / 2 1 1. First: 3 2 5 2 = 12, second: 1 5 5 1 = 12. Total 24.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int cherryPickup(vector<vector<int>>& grid) {
        int n=grid.size(),m=grid[0].size();
        vector<vector<int>>dp(m,vector<int>(m,-1));
        dp[0][m-1]=grid[0][0]+grid[0][m-1];
        for(int i=1;i<n;i++){
            vector<vector<int>>tdp(m,vector<int>(m,-1));
            for(int j=0;j<m;j++){
                for(int k=0;k<m;k++){
                    int sum=-1;
                    for(int a=-1;a<2;a++){
                        for(int b=-1;b<2;b++){
                            if(j+a>=0 && j+a<m && k+b>=0 && k+b<m){
                                if(dp[j+a][k+b]!=-1){
                                    sum=max(sum,dp[j+a][k+b]);
                                }
                            }
                        }
                    }
                    if(sum!=-1){
                        if(j==k){
                            tdp[j][k]=sum+grid[i][j];
                        }else{
                            tdp[j][k]=sum+grid[i][j]+grid[i][k];
                        }
                    }
                }
            }
            dp=tdp;
        }
        int ans=-1;
        for(auto i:dp){
            for(auto j:i){
                ans=max(ans,j);
            }
        }
        return ans;
    }
};
```
</details>

<details><summary><b>Code</b> (recursion with memo)</summary>

```cpp
int recur(vector<vector<int>>&grid,int ai,int aj,int bi,int bj,vector<vector<int>>&memo){
    int n=grid.size(),m=grid[0].size();
    if(ai<0 || bi<0 || aj<0 || bj<0 || ai>=n || bi>=n || aj>=m || bj>=m){
        return -1;
    }
    if(memo[ai*m+aj][bi*m+bj]!=-1){
        return memo[ai*m+aj][bi*m+bj];
    }
    int ans=0;
    vector<int>v={-1,0,1};
    for(int i=0;i<3;i++){
        for(int j=0;j<3;j++){
            ans=max(ans,recur(grid,ai+1,aj+v[i],bi+1,bj+v[j],memo));
        }
    }
    if(ai==bi && aj==bj){
        memo[ai*m+aj][bi*m+bj]=grid[ai][aj]+ans;
        return grid[ai][aj]+ans;
    }else{
        memo[ai*m+aj][bi*m+bj]=grid[ai][aj]+grid[bi][bj]+ans;
        return grid[ai][aj]+grid[bi][bj]+ans;
    }
}
// call: vector<vector<int>>memo(n*m,vector<int>(n*m,-1)); recur(grid,0,0,0,m-1,memo)
```
</details>
