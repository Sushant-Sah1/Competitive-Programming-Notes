# Largest Divisible Subset
[LeetCode 368](https://leetcode.com/problems/largest-divisible-subset/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** after sorting, if b%a==0 and c%b==0 then c%a==0. So checking only with the previous one is enough, and it is just LIS.

<!-- used:start -->
**Used in**
- [DP / Longest Increasing Subsequence](../Topics/DP/LIS/Questions.md#the-same-lis-with-another-condition): The same LIS with another condition
<!-- used:end -->

## Statement
From distinct positive integers, find the largest subset where for every pair one divides the other.

## Full logic
1. The order doesn't matter in a subset, so sort it first. Now a smaller one is always on the left.
2. For a<b<c: if a divides b and b divides c, then a divides c. So we don't have to check all the pairs, only the neighbours in the chosen list.
3. Now it is LIS with another condition: j can come before i if nums[i]%nums[j]==0.
4. Store the previous index to print it, same as printing the LIS.

**Example:** 1 2 3 8. Chains: 1,2,8 and 1,3. Answer 1 2 8.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    vector<int> largestDivisibleSubset(vector<int>& nums) {
        sort(nums.begin(),nums.end());
        int n=nums.size();
        vector<int>count(n,0);
        vector<int>prev(n,-1);
        for(int i=0;i<n;i++){
            int c=i;
            for(int j=0;j<n;j++){
                if(nums[i]%nums[j]==0 && count[c]<count[j]){
                    c=j;
                }
            }
            prev[i]=c;
            count[i]=count[c]+1;
        }
        int b=0;
        for(int i=0;i<n;i++){
            if(count[b]<count[i]){
                b=i;
            }
        }
        vector<int>ans;
        while(true){
            if(prev[b]==b){
                ans.push_back(nums[b]);
                break;
            }
            ans.push_back(nums[b]);
            b=prev[b];
        }
        return ans;
    }
};
```
</details>
