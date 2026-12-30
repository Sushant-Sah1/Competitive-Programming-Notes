# Target Sum
[LeetCode 494](https://leetcode.com/problems/target-sum/description/) | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** the + numbers are one subset and the - numbers are the other. So it is the same as counting partitions with difference = target.

<!-- used:start -->
**Used in**
- [DP / Counting Ways (Knapsack)](../Topics/DP/Counting/Questions.md#sum-and-difference-fix-one-part): Sum and difference fix one part
<!-- used:end -->

## Statement
Put + or - before each number. Count the expressions which give target.

## Full logic
**Way 1 (code below):** keep a map of every value that can be made till now and its number of ways. For each number i, every old value v goes to v+i and v-i with its ways. A map is used because the values can be negative.

**Way 2:** let the + numbers have sum s1 and the - numbers have sum s2. Then s1-s2=target, which is exactly [Count Partitions With Given Difference](Count-Partitions-With-Given-Difference.md).

**Example:** 1 1 1 1 1, target 3. Exactly one number must be negative, so 5 ways.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int findTargetSumWays(vector<int>& nums, int target) {
        unordered_map<int,int>mp;
        mp[0]=1;
        for(auto i:nums){
            unordered_map<int,int>temp;
            for(auto j:mp){
                temp[j.first-i]+=j.second;
                temp[j.first+i]+=j.second;
            }
            mp=temp;
        }
        return mp[target];
    }
};
```
</details>
