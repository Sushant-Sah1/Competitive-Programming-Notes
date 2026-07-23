# [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/description/)  

>Given an integer array nums, return the length of the longest strictly increasing subsequence.


>O(n^2)

>HERE IT IS 2D DP , WHERE DP STATE IS TILL ITH INDX WHAT IS THE LONGEST INCREASING SUBSEQUENCE FOR EACH ELEMENT OCCURING INT HE SEQUNCE including that element.

>now we need to get lis for all prev which are smaller then a[i] because there might be a case where a element much smaller then cur have big lis than a element just smaller that it eg-> 4,1,2,3,5 at end at 5 lis is 4 which is formed by taking 3whose lis is 3 
```cpp  
class Solution {
public:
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
};
```
>O(nlogn)

>FOR NLOGN LOGIC WATTCH THIS https://www.youtube.com/watch?v=on2hvxBXJH4&list=PLgUwDviBIf0qUlt5H_kiKYaNSqJ81PMMY&index=44

>for this maintain an array representing lis lenght(this may/may not be lis but we r just concenred about lenght)  

>if(arr[i]>last element , push-back it in array ) else we find the element in the array >=arr[i] and replace it in that position.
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