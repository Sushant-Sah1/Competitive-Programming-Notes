# [Partition A Set Into Two Subsets With Minimum Absolute Sum Difference](https://www.geeksforgeeks.org/problems/minimum-sum-partition3317/1)  

>Given an array arr[]  containing non-negative integers, the task is to divide it into two sets set1 and set2 such that the absolute difference between their sums is minimum and find the minimum difference.

- here note that if i can have sum of subsequence s and toal sum is t , then rest subsequnce [or as per question the other subset] has sum t-s; need to minimize (t-s)-s=t-2*s so just make s as close to half of t as possible
- to do this boolean knpasak till total/2 and take whatever is the maixmum value.
{note that i am consider smaller part to have sum s...}
- double it and reduce by t to get minimum difference between 2 partioned subuequeucnes which are exhaustive  

```cpp  
class Solution {

  public:
    int minDifference(vector<int>& arr) {
        // Your code goes here
        int t=0;
        for(auto i:arr){
            t+=i;
        }
        int n=arr.size();
        int sum=t/2;
        sum++;
        vector<vector<bool>>dp(sum+1,vector<bool>(n+1,false));
        for(int i=0;i<=n;i++){
            dp[0][i]=true;
        }
        for(int i=1;i<=sum;i++){
            for(int j=1;j<=n;j++){
                dp[i][j]=dp[i][j-1];
                if(arr[j-1]<=i){
                    dp[i][j]=dp[i][j]||dp[i-arr[j-1]][j-1];
                }
            }
        }
        int ans=INT_MAX;
        for(int i=0;i<=sum;i++){
            if(dp[i][n]){
                ans=min(ans,abs(2*i-t));
            }
        }
        return ans;
    }
};

```