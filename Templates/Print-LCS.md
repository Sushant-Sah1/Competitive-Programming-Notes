# Print LCS

```cpp
string findLCS(int n, int m,string &s1, string &s2){
    vector<vector<int>>dpb(n+1,vector<int>(m+1,-1)),dp(n+1,vector<int>(m+1,0));
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(s1[i-1]==s2[j-1]){
                dp[i][j]=1+dp[i-1][j-1];
                dpb[i][j]=0;
            }else{
                if(dp[i-1][j]>dp[i][j-1]){
                    dp[i][j]=dp[i-1][j];
                    dpb[i][j]=-1;
                }else{
                    dp[i][j]=dp[i][j-1];
                    dpb[i][j]=1;
                }
            }
        }
    }
    string ans="";
    int i=n,j=m;
    while(i>0 && j>0){
        if(dpb[i][j]==0){
            ans+=s1[i-1];
            i--;
            j--;
        }else if(dpb[i][j]==-1){
            i--;
        }else if(dpb[i][j]==1){
            j--;
        }
    }
    reverse(ans.begin(),ans.end());
    return ans;
}
```
