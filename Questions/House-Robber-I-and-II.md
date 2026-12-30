# House Robber I and II
[LeetCode 198](https://leetcode.com/problems/house-robber/description/), [LeetCode 213](https://leetcode.com/problems/house-robber-ii/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** take or not take. If you take this house, the previous one can't be taken, so go back 2 places.

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#take-it-or-leave-it): Take it or leave it
<!-- used:end -->

## Statement
Each house has some money. Two adjacent houses can't both be robbed. Find the max money. In II the houses are in a circle, so the first and the last are also adjacent.

## Full logic
1. dp[i] = max money from the first i houses.
2. **Not take** house i: dp[i-1].
3. **Take** house i: a[i]+dp[i-2], as i-1 is not allowed.
4. `dp[i]=max(dp[i-1],a[i]+dp[i-2])`. Only two old values are needed.

**For the circle:** the first and the last can't be taken together. So at least one of them is left out.
- leave the last: solve houses 1 to n-1
- leave the first: solve houses 2 to n
- answer is the max of both. If n is 1, there is only that house.

**Example:** 2 7 9 3 1. dp = 2, 7, 11, 11, 12. So 12 (2+9+1).

**Example (circle):** 2 3 2. Without the last it is 3, without the first it is 3. Taking 2 and 2 isn't allowed. So 3.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int solve(vector<int>&nums,int l,int r){
        // best for the houses from l to r
        int prevprev=0,prev=0;
        for(int i=l;i<=r;i++){
            int cur=max(prev,nums[i]+prevprev);
            prevprev=prev;
            prev=cur;
        }
        return prev;
    }
    // House Robber I
    int rob(vector<int>&nums){
        return solve(nums,0,nums.size()-1);
    }
    // House Robber II, houses are in a circle
    int robCircle(vector<int>&nums){
        int n=nums.size();
        if(n==1){
            return nums[0];
        }
        return max(solve(nums,0,n-2),solve(nums,1,n-1));
    }
};
```
</details>
