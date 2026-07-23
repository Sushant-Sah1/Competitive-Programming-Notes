# [Subset Sum Problem](https://www.geeksforgeeks.org/problems/subset-sum-problem-1611555638/1)  

>Given an array of positive integers arr[] and a value sum, determine if there is a subset of arr[] with sum equal to given sum. 

     
```cpp  
class Solution {
  public:
    bool isSubsetSum(vector<int>& arr, int sum) {
        // code here
        int n=arr.size();
        vector<vector<bool>>dp(sum+1,vector<bool>(n+1,false));  
        for(int i=0;i<=n;i++){
            dp[0][i]=true;
        } 
        for(int i=1;i<=sum;i++){
            for(int j=1;j<=n;j++){
                if(i>=arr[j-1]){
                    dp[i][j]=dp[i-arr[j-1]][j-1];
                }
                dp[i][j]=dp[i][j] || dp[i-1][j];
            }
        }
        return dp[sum][n];
    }
};
```