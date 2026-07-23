# [Number of Longest Increasing Subsequence](https://leetcode.com/problems/number-of-longest-increasing-subsequence/description/)  

>Given an integer array nums, return the number of longest increasing subsequences.  
Notice that the sequence has to be strictly increasing.

>maintain a vector counting the number of ways we can make this lis ending at that index.

>while iterating if the the lis before that indx can be formed from another prev indx include it in the count.

>if we get a better lis (before indx), then update it as well as the coutner to be equal to number of ways to make it.

>now for answer go thought the dp array and find lis of all the elements then go thought the dpc array and in the answer include all the counts for all the indx that have dp equal to lis (done in single loop greedily in the code)
```cpp  
class Solution {
public:
    int findNumberOfLIS(vector<int>& nums) {
        int n=nums.size();
        vector<int>dp(n,-1),dpc(n,0);
        int maxi=0;
        for(int i=0;i<n;i++){
            int t=0,tc=1;
            for(int j=0;j<i;j++){
                if(nums[j]<nums[i]){
                    // t=max(t,dp[j]);
                    if(dp[j]==t){
                        tc+=dpc[j];
                    }else if(dp[j]>t){
                        t=dp[j];
                        tc=dpc[j];
                    }
                }
            }
            dp[i]=1+t;
            dpc[i]=tc;
            maxi=max(maxi,dp[i]);
        }
        int ans=0;
        for(int i=0;i<n;i++){
            if(dp[i]==maxi){
                ans+=dpc[i];
            }
        }
        return ans;

    }
};
```