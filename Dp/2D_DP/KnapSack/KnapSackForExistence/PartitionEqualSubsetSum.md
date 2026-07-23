# [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/description/)  

>Given an integer array nums, return true if you can partition the array into two subsets such that the sum of the elements in both subsets is equal or false otherwise.

> using knapsack for total/2 (ensure total is even)

- AS SUM OF BOTH PARTITIONS IS SAME , IT IS SAME AS IF WE AN GET PARTITION WITH SUM S/2;

```cpp  
class Solution {
public:
    bool canPartition(vector<int>& nums) {
        int sum=0;
        for(auto i:nums){
            sum+=i;
        }
        if(sum%2==1){
            return false;
        }
        int k=sum/2,n=nums.size();
        vector<vector<bool>>dp(k+1,vector<bool>(n+1,false));
        for(int i=0;i<=n;i++){
            dp[0][i]=true;
        }
        for(int i=1;i<=k;i++){
            for(int j=1;j<=n;j++){
                dp[i][j]=dp[i][j-1];
                if(i>=nums[j-1]){
                    dp[i][j]=dp[i][j]||dp[i-nums[j-1]][j-1];
                }
            }
        }
        return dp[k][n];
    }
};
```