# Minimum Path Sum
[LeetCode 64](https://leetcode.com/problems/minimum-path-sum/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** a cell can be reached only from above or from the left. Take the cheaper one.

<!-- used:start -->
**Used in**
- [DP / DP on Grids](../Topics/DP/Grid/Questions.md#from-the-cells-already-solved): From the cells already solved
<!-- used:end -->

## Statement
From the top left to the bottom right of a grid, moving only right or down. Find the least sum of the cells on the path.

## Full logic
1. dp[i][j] = least sum to reach (i,j).
2. `dp[i][j]=grid[i][j]+min(dp[i-1][j],dp[i][j-1])`.
3. First row: only from the left. First column: only from above.
4. Only the row above is used, so keep `v` (old row) and `temp` (current row). Copy temp to v only after the row is **finished**.

**Example:** 1 3 1 / 1 5 1 / 4 2 1. Path 1 3 1 1 1 = 7.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int minPathSum(vector<vector<int>>& grid) {
        int n=grid.size(),m=grid[0].size();
        vector<int>v(m,0),temp(m,0);
        for(int i=0;i<n;i++){
            for(int j=0;j<m;j++){
                if(i==0 && j==0){
                    temp[j]=grid[i][j];
                }else if(j==0){
                    temp[j]=v[j]+grid[i][j];
                }else if(i==0){
                    temp[j]=temp[j-1]+grid[i][j];
                }else{
                    temp[j]=grid[i][j]+min(v[j],temp[j-1]);
                }
            }
            v=temp;
        }
        return v[m-1];
    }
};
```
</details>

<details><summary><b>Code</b> (recursion, memo and table)</summary>

```cpp
// recursion
int f(int i,int j,vector<vector<int>>&grid){
    if(i==0 && j==0){
        return grid[i][j];
    }else if(i==0){
        return grid[i][j]+f(i,j-1,grid);
    }else if(j==0){
        return grid[i][j]+f(i-1,j,grid);
    }
    return grid[i][j]+min(f(i-1,j,grid),f(i,j-1,grid));
}
// memo
int f(int i,int j,vector<vector<int>>&grid,vector<vector<int>>&dp){
    if(dp[i][j]!=-1){
        return dp[i][j];
    }
    if(i==0 && j==0){
        dp[i][j]=grid[i][j];
    }else if(i==0){
        dp[i][j]=grid[i][j]+f(i,j-1,grid,dp);
    }else if(j==0){
        dp[i][j]=grid[i][j]+f(i-1,j,grid,dp);
    }else{
        dp[i][j]=grid[i][j]+min(f(i-1,j,grid,dp),f(i,j-1,grid,dp));
    }
    return dp[i][j];
}
// both are called with the last cell: f(n-1,m-1,grid) and f(n-1,m-1,grid,dp)

// table
int minPathTable(vector<vector<int>>&grid){
    int n=grid.size(),m=grid[0].size();
    vector<vector<int>>dp(n,vector<int>(m,-1));
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            if(i==0 && j==0){
                dp[i][j]=grid[i][j];
            }else if(i==0){
                dp[i][j]=dp[i][j-1]+grid[i][j];
            }else if(j==0){
                dp[i][j]=dp[i-1][j]+grid[i][j];
            }else{
                dp[i][j]=grid[i][j]+min(dp[i-1][j],dp[i][j-1]);
            }
        }
    }
    return dp[n-1][m-1];
}
```
</details>
