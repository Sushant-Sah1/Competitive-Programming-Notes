# [Largest Divisible Subset ](https://leetcode.com/problems/largest-divisible-subset/description/)  

>Given a set of distinct positive integers nums, return the largest subset answer such that every pair (answer[i], answer[j]) of elements in this subset satisfies:  
answer[i] % answer[j] == 0, or 
answer[j] % answer[i] == 0
If there are multiple solutions, return any of them.

>key concept is that is a is less than b which is less than c , if b%a==0 and c%b==0 then c%a wil always be 0, so just need to find longest non deacreasing sequence such that bigger%prevendingelement==0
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