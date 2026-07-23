# [Printing Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/description/)  

>You are given an array of integers arr[], return the Longest Increasing Subsequence (LIS) of the given array.
LIS is the longest subsequence where each element is strictly greater than the previous one.
Note: If multiple LIS of the same maximum length exist, return the one that appears first based on the lexicographical order of their indices (i.e., the earliest combination of positions from the original sequence).


>O(n^2)

>HERE IT IS 2D DP , WHERE DP STATE IS TILL ITH INDX WHAT IS THE LONGEST INCREASING SUBSEQUENCE FOR EACH ELEMENT OCCURING INT HE SEQUNCE including that element.

>now we need to get lis for all prev which are smaller then a[i] because there might be a case where a element much smaller then cur have big lis than a element just smaller that it eg-> 4,1,2,3,5 at end at 5 lis is 4 which is formed by taking 3whose lis is 3 
```cpp  
class Solution {
  public:
    vector<int> getLIS(vector<int>& arr) {
        // Code here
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