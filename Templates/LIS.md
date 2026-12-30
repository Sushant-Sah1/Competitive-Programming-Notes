# Longest Increasing Subsequence

## O(n^2)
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

## O(nlogn)
The array may not be the LIS itself, only its length is right.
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
