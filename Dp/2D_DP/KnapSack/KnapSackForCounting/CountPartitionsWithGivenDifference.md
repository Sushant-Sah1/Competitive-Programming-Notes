# [Count Partitions With Given Difference](https://www.geeksforgeeks.org/problems/partitions-with-given-difference/1)  

>Given an array arr[] and an integer diff, count the number of ways to partition the array into two subsets such that the difference between their sums is equal to diff.

Note: A partition in the array means dividing an array into two subsets say S1 and S2 such that the union of S1 and S2 is equal to the original array and each element is present in only one of the subsets.


```cpp  
class Solution {
  public:
    int countPartitions(vector<int>& arr, int diff) {
        // Code here
        // s1-s2=diff
        // s1+s2=sum;
        // 2*s1-sum=diff
        // (diff+sum)/2=s1
        // diff+sum==even must
        int sum=0;
        for(auto i:arr){
            sum+=i;
        }
        if((diff+sum)%2!=0){
            return 0;
        }
        vector<int>b;
        int c=0;
        for(auto i:arr){
            if(i!=0){
                b.push_back(i);
            }
        }
        int k=(diff+sum)/2;
        int n=b.size();
        vector<vector<int>>dp(n+1,vector<int>(k+1,0));
        for(int i=0;i<=n;i++){
            dp[i][0]=1;
        }
        for(int i=1;i<=n;i++){
            for(int j=1;j<=k;j++){
                dp[i][j]=dp[i-1][j];
                if(b[i-1]<=j){
                    dp[i][j]+=dp[i-1][j-b[i-1]];
                }
            }
        }
        return dp[n][k]*(1<<(arr.size()-b.size()));
    }
};
```