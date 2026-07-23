# [Triangle](https://leetcode.com/problems/triangle/description/)  

- smiliar to minimum path sum
- dp state dp[i][j] -> minimum path sum to reach this from 0,0 . if we at i row and in that jth index then canmove to j,j+1 index in next row

     
```cpp  
class Solution {
public:

    int recur(vector<vector<int>>& triangle,int i,int j){
        // cout<<i<<' '<<j<<' '<<triangle.size()<<' '<<triangle[0].size()<<endl;
        if(i==triangle.size() || j==triangle[i].size() || i<0 || j<0){
            return  -1;
        }
        int l=recur(triangle,i+1,j);
        int r=recur(triangle,i+1,j+1);
        // cout<<triangle[i][j]<<' '<<l<<' '<<r<<endl;
        if(l==-1 && r==-1){
            return triangle[i][j];
        }else if(l==-1){
            return triangle[i][j]+r;
        }else if(r==-1){
            return triangle[i][j]+l;
        }else{
            return triangle[i][j]+min(l,r);
        }
    }

    int minimumTotal(vector<vector<int>>& triangle) {
        for(int i=1;i<triangle.size();i++){
            for(int j=0;j<=i;j++){
                if(j==0){
                    triangle[i][j]+=triangle[i-1][j];
                }else if(j==triangle[i].size()-1){
                    triangle[i][j]+=triangle[i-1][j-1];
                }else{
                    triangle[i][j]+=min(triangle[i-1][j],triangle[i-1][j-1]);
                }
            }
        }
        int ans=INT_MAX;
        for(auto i:triangle[triangle.size()-1]){
            ans=min(ans,i);
        }
        // return recur(triangle,0,0);
        return ans;
    }
};
```