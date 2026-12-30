# Longest Increasing Subsequence (length and printing)
[LeetCode 300](https://leetcode.com/problems/longest-increasing-subsequence/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** dp[i] = longest one **ending at i**. The last element is all we need to know to add the next one.

<!-- used:start -->
**Used in**
- [DP / Longest Increasing Subsequence](../Topics/DP/LIS/Questions.md#best-one-ending-at-i): Best one ending at i
<!-- used:end -->

## Statement
Given an array, find the length of the longest strictly increasing subsequence. In the printing version, return the subsequence itself.

## Full logic
**O(n^2)**
1. dp[i] = length of the longest increasing subsequence which ends at a[i], including a[i].
2. The element before a[i] can be any smaller one on the left. So check **all** of them and take the best: `dp[i]=1+max(dp[j])` for j<i and a[j]<a[i].
3. Only checking the closest smaller value is wrong. In 4 1 2 3 5, for the 5 both 4 and 3 are smaller, but 4 has length 1 and 3 has length 3.
4. The code keeps the dp in a map (value -> best length), so we stop as soon as the value isn't smaller.

**O(nlogn)**
1. Keep a sorted array `ans`, where ans[len-1] = the smallest last element of an increasing subsequence of that length.
2. For a new x: if it is bigger than everything, push it. Otherwise replace the first element which is >=x, as x is a better (smaller) ending for that length.
3. The size of `ans` is the answer. `ans` itself may not be a real subsequence, only its length is right.

**Example:** 10 9 2 5 3 7. ans goes 10 → 9 → 2 → 2 5 → 2 3 → 2 3 7. Length 3.

**Printing it**
1. Also store for each i the index which it came from (`mpprev[i]`), and itself if it is the first one.
2. Start from the index with the biggest dp, keep going to mpprev, and reverse at the end.

<details><summary><b>Code</b> (O(nlogn))</summary>

```cpp
class Solution {
public:
    int lengthOfLIS(vector<int>& nums) {
        vector<int>ans;
        for(auto i:nums){
            auto it=lower_bound(ans.begin(),ans.end(),i);
            if(it==ans.end()){
                ans.push_back(i);
            }else{
                int x=it-ans.begin();
                ans[x]=i;
            }
        }
        return ans.size();
    }
};
```
</details>

<details><summary><b>Code</b> (printing, O(n^2))</summary>

```cpp
class Solution {
  public:
    vector<int> getLIS(vector<int>& arr) {
        int n=arr.size();
        vector<int>mpc(n,0);
        vector<int>mpprev(n,-1);
        for(int i=0;i<n;i++){
            int c=i;
            for(int j=0;j<i;j++){
                if(arr[j]<arr[i]){
                    if(mpc[j]>mpc[c]){
                        c=j;
                    }
                }
            }
            mpprev[i]=c;
            mpc[i]=(mpc[c]+1);
        }
        int c=0;
        for(int i=0;i<n;i++){
            if(mpc[i]>mpc[c]){
                c=i;
            }
        }
        vector<int>ans;
        while(true){
            if(c==mpprev[c]){
                ans.push_back(arr[c]);
                break;
            }
            ans.push_back(arr[c]);
            c=mpprev[c];
        }
        reverse(ans.begin(),ans.end());
        return ans;
    }
};
```
</details>
