>AS WE HAVE TO FIND ALL POSSIBLE WAYS , RECURSION

     
```cpp  
class Solution {
public: 
    //RECURSION
    int f(int i,int j,vector<vector<int>>& grid){
        if(i==0 && j==0){
            return grid[i][j];
        }else if(i==0){
            return grid[i][j]+f(i,j-1,grid);
        }else if(j==0){
            return grid[i][j]+f(i-1,j,grid);
        }
        return grid[i][j]+min(f(i-1,j,grid),f(i,j-1,grid));
    }
    //MEMOISATION
    int f(int i,int j,vector<vector<int>>& grid,vector<vector<int>>&dp){
        if(dp[i][j]!=-1){
            return dp[i][j];
        }
        if(i==0 && j==0){
            dp[i][j]=grid[i][j];
            return dp[i][j];
        }else if(i==0){
            dp[i][j]=grid[i][j]+f(i,j-1,grid,dp);
            return dp[i][j];
        }else if(j==0){
            dp[i][j]=grid[i][j]+f(i-1,j,grid,dp);
            return dp[i][j];
        }
        dp[i][j]=grid[i][j]+min(f(i-1,j,grid,dp),f(i,j-1,grid,dp));
        return dp[i][j];
    }
    int uniquePaths(int m, int n) {
        //TABULATION
        // vector<vector<int>>dp(obstacleGrid.size(),vector<int>(obstacleGrid[0].size(),-1));
        // vector<vector<int>>dp(grid.size(),vector<int>(grid[0].size(),-1));
        // for(int i=0;i<grid.size();i++){
        //     for(int j=0;j<grid[0].size();j++){
        //         if(i==0 && j==0){
        //             dp[i][j]=grid[i][j];
        //         }else if(i==0){
        //             dp[i][j]=dp[i][j-1]+grid[i][j];
        //         }else if(j==0){
        //             dp[i][j]=dp[i-1][j]+grid[i][j];
        //         }else{
        //             dp[i][j]=grid[i][j]+min(dp[i-1][j],dp[i][j-1]);
        //         }
        //     }
        // }
        // return dp[grid.size()-1][grid[0].size()-1];

        // SPACE OPTIMIZATION
        vector<int>v(grid[0].size(),0);
        vector<int>temp(grid[0].size(),0);
        for(int i=0;i<grid.size();i++){
            for(int j=0;j<grid[0].size();j++){
                if(j==0){
                    temp[j]=v[j]+grid[i][j];
                }else if(i==0){
                    temp[j]=grid[i][j]+temp[j-1];
                }else{
                    temp[j]=grid[i][j]+min(v[j],temp[j-1]);
                }
                v=temp;
            }
        }
        return v[v.size()-1];
    }
};
```