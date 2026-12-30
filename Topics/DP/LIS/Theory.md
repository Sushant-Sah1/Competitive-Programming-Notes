# Longest Increasing Subsequence

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
The longest subsequence (order stays, elements can be skipped) where each element is bigger than the previous one.

In 4 1 2 3 5 it is 1 2 3 5, length 4.

## Thinking of the dp
To add a[i] at the end, we only need to know the **last element** of the old subsequence. So dp[i] = best length **ending at i**, including i.

`dp[i]=1+max(dp[j])` for all j<i with a[j]<a[i]

We need to check all the smaller ones. A much smaller element can have a longer subsequence than one which is just smaller.

![dp of each element](../../../images/lis.png)

## O(n^2)
Here a map stores value -> best length, so the loop stops when values become >=i.
```cpp
int lengthOfLIS(vector<int>& nums) {
    map<int,int>mp;
    int ans=0;
    for(auto i:nums){
        int c=0;
        for(auto j:mp){
            if(j.first<i){
                c=max(c,j.second);
            }else{
                break;
            }
        }
        mp[i]=c+1;
        ans=max(ans,mp[i]);
    }
    return ans;
}
```

## O(nlogn)
Keep an array `ans`, where ans[len-1] = smallest last element for that length. A smaller ending is always better, because more elements can come after it.

- x is bigger than all: push it, length increases
- else: replace the first one which is >=x
```cpp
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
```

**Use case:** 10 9 2 5 3 7 1

| x | ans | what happened |
|---|---|---|
| 10 | 10 | push |
| 9 | 9 | replace 10 |
| 2 | 2 | replace 9 |
| 5 | 2 5 | push |
| 3 | 2 3 | replace 5 |
| 7 | 2 3 7 | push |
| 1 | 1 3 7 | replace 2 |

Length is 3. But 1 3 7 isn't a real subsequence (1 comes at the end). **Only the length is right.**

`lower_bound` is for strictly increasing. For non-decreasing use `upper_bound`, so that equal elements are pushed.

[Lecture for the O(nlogn) way](https://www.youtube.com/watch?v=on2hvxBXJH4)

## Printing it
Store for each i which index it came from, and walk back from the best one. Full code: [Longest Increasing Subsequence](../../../Questions/Longest-Increasing-Subsequence.md).

## LIS with another condition
"a[j]<a[i]" can be anything, as long as it is **transitive**: if x can come before y, and y before z, then x can come before z. Then checking only the previous one is enough. If the order isn't important, sort first.

## Longest one through each element
Calculate it from the left (ending at i) and from the right (starting at i). Then `left[i]+right[i]-1`.

## What to look for
- some elements stay and others are removed or changed, and the ones that stay must be in order
- pairs have a "comes before" relation, and we need the longest chain
- n is around 5000 for O(n^2)

## Ideas and their questions
<!-- ideas:start -->
- [Best one ending at i](Questions.md#best-one-ending-at-i): Longest Increasing Subsequence (length and printing), Number of Longest Increasing Subsequence
- [The same LIS with another condition](Questions.md#the-same-lis-with-another-condition): Largest Divisible Subset, Longest String Chain, Parabola Independence
- [The ones that stay form the LIS](Questions.md#the-ones-that-stay-form-the-lis): Mukhammadali and the Smooth Array
- [From both sides](Questions.md#from-both-sides): Longest Bitonic Subsequence, Parabola Independence
- [No decreasing subsequence of length 3](Questions.md#no-decreasing-subsequence-of-length-3): Inversion Graph Coloring (Easy)
<!-- ideas:end -->
