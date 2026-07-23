Unique Paths II [https://leetcode.com/problems/unique-paths-ii/description/]
     
```cpp  
class Solution {
public: 
    //RECURSION
    int f(int i,int j,vector<vector<int>>& obstacleGrid){
        if(i<0 || j<0){
            return 0;
        }
        if(obstacleGrid[i][j]==1){
            return 0;
        }
        if(i==0 && j==0){
            return 1;
        }
        return f(i-1,j,obstacleGrid)+f(i,j-1,obstacleGrid);
    }
    //MEMOISATION
    int f(int i,int j,vector<vector<int>>& obstacleGrid,vector<vector<int>>&dp){
        if(i<0 || j<0){
            return 0;
        }
        if(obstacleGrid[i][j]==1){
            dp[i][j]=0;
            return dp[i][j];
        }
        if(i==0 && j==0){
            dp[i][j]=1;
            return dp[i][j];
        }
        dp[i][j]=f(i-1,j,obstacleGrid,dp)+f(i,j-1,obstacleGrid,dp);
        return dp[i][j];
    }
    int uniquePaths(int m, int n) {
        //TABULATION
        // vector<vector<int>>dp(obstacleGrid.size(),vector<int>(obstacleGrid[0].size(),-1));
        // for(int i=0;i<obstacleGrid.size();i++){
        //     for(int j=0;j<obstacleGrid[0].size();j++){
        //         if(obstacleGrid[i][j]==1){
        //             dp[i][j]=0;
        //         }else if(i==0 && j==0){
        //             dp[i][j]=1;
        //         }else if(i==0){
        //             dp[i][j]=dp[i][j-1];
        //         }else if(j==0){
        //             dp[i][j]=dp[i-1][j];
        //         }else{
        //             dp[i][j]=dp[i-1][j]+dp[i][j-1];
        //         }
        //     }
        // }
        // return dp[obstacleGrid.size()-1][obstacleGrid[0].size()-1];

        // SPACE OPTIMIZATION
        vector<int>v(n,0);
        vector<int>temp(n,0);
        v[0]=1;
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(obstacleGrid[i][j]==1){
                    temp[j]=0;
                }else{
                    if(j==0){
                        temp[j]=(v[j]);
                    }else{
                        temp[j]=(temp[j-1]+v[j]);
                    }
                }
            }
            v=temp;
        }
        return v.back();
    }
};
```