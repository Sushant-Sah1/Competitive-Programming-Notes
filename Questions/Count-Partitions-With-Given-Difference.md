# Count Partitions With Given Difference
[GeeksforGeeks](https://www.geeksforgeeks.org/problems/partitions-with-given-difference/1) | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** difference of two parts is given and their total is known, so one part's sum is fixed: `(diff+sum)/2`. Then just count subsets.

<!-- used:start -->
**Used in**
- [DP / Counting Ways (Knapsack)](../Topics/DP/Counting/Questions.md#sum-and-difference-fix-one-part): Sum and difference fix one part
<!-- used:end -->

## Statement
Count the ways to divide the array into two subsets s1 and s2 such that s1-s2=diff.

## Full logic
1. s1-s2=diff and s1+s2=sum. Add both: 2*s1=diff+sum, so s1=(diff+sum)/2.
2. If diff+sum is odd then 0 ways.
3. Now count the subsets with sum s1.
4. Zeros can go in any part without changing anything. So remove them, count, and multiply by 2^(zeros).

**Example:** 5 2 6 4, diff=3. sum=17, s1=10. Only {6,4} makes 10, so 1 way.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
  public:
    int countPartitions(vector<int>& arr, int diff) {
        // s1-s2=diff
        // s1+s2=sum;
        // (diff+sum)/2=s1
        int sum=0;
        for(auto i:arr){
            sum+=i;
        }
        if((diff+sum)%2!=0){
            return 0;
        }
        vector<int>b;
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
</details>
