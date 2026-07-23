# [Longest Bitonic subsequence](https://www.geeksforgeeks.org/problems/longest-bitonic-subsequence0824/1)  

>Given an array of positive integers. Find the maximum length of Bitonic subsequence. 
A subsequence of array is called Bitonic if it is first strictly increasing, then strictly decreasing. Return the maximum length of bitonic subsequence.  
Note : A strictly increasing or a strictly decreasing sequence should not be considered as a bitonic sequence

>dp steate is at ith indx what is lenght of the longest increasing and decreasing(complete bitoinc). but in decreasing part if the element does have bitonic if the lenght is 1(if lenght is one the code represent justa decreasing sequence so not to be considered while taking maximum in the answer).

>for increasing part just take maximum of all elements smaller than given element before it and add 1 to it (same as lis)

>for decreasing part obly incluse increasing part to start a bitonic if the lenght of increasing part is greater than 2(if increasing part is 1 then it wont be increase and sequnce will be like this 39(inc=1) 30(this ith element)). also for decreasing part ensure that its lenght is greater than 1(else it will bo normal deacreaing) techinically if it is bitnoic dec lenght should be atleast 3 (>2) as shown in the code.
```cpp  
class Solution {
  public:
    int longestBitonicSequence(int n, vector<int> &nums) {
        // code here
        vector<vector<int>>dp(n,vector<int>(2,1));
        // 0->inc , 1->dec
        int ans=0;
        for(int i=1;i<n;i++){
            int dec=0,inc=0;
            for(int j=0;j<i;j++){
                if(nums[i]>nums[j]){
                    inc=max(inc,dp[j][0]);
                }else if(nums[i]<nums[j]){
                    if(dp[j][0]>1){
                        dec=max(dec,dp[j][0]);
                    }
                    if(dp[j][1]>2){
                        dec=max(dec,dp[j][1]);
                    }
                }
            }
            dp[i]={inc+1,dec+1};
            if(dec>0){
               ans=max(ans,dec+1);
            }
            
        }
        return ans;
    }
};

```

>or we could just take lis from back and lis from front and at each indx front+back-1

```cpp  
class Solution {
  public:
    int longestBitonicSequence(int n, vector<int> &nums) {
        // code here
        vector<vector<int>>dp(n);
        // 0->inc front , 1->inc back
        int ans=0;
        for(int i=0;i<n;i++){
            int inc=0;
            for(int j=0;j<i;j++){
                if(nums[i]>nums[j]){
                    inc=max(inc,dp[j][0]);
                }
            }
            dp[i].push_back(inc+1);
        }
        for(int i=n-1;i>=0;i--){
            int inc=0;
            for(int j=n-1;j>i;j--){
                if(nums[i]>nums[j]){
                    inc=max(inc,dp[j][1]);
                }
            }
            dp[i].push_back(inc+1);
        }
        for(int i=0;i<n;i++){
            if(dp[i][0]>1 && dp[i][1]>1){
                ans=max(ans,dp[i][0]+dp[i][1]-1);
            }
        }
        return ans;
    }
};
```