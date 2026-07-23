# [Cherry Pickup II](https://leetcode.com/problems/cherry-pickup-ii/description/)  


- in this note that we cant do greedily takes states that maximum index b will go left or a will go right .
- things might overlap and considering only 1 bot at time is wrong , we need to consider them together

- ai,aj,bi,bj marks position of a,b
- we can do it recursively
- also optimize using memoisation then further by tabulation

     
```cpp  
class Solution {
public:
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
    int cherryPickup(vector<vector<int>>& grid) {
        // int n=grid.size(),m=grid[0].size();
        // vector<vector<int>>memo(n*m,vector<int>(n*m,-1));
        // return recur(grid,0,0,0,grid[0].size()-1,memo);

        // for tabulation dp[i][j][k] => i denotes ith row and j index of a and k index of b
        // directly making space optimzed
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