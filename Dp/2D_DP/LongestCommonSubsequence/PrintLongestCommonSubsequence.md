# [Print Longest Common Subsequence](https://www.naukri.com/code360/problems/print-longest-common-subsequence_8416383?leftPanelTabValue=PROBLEM)  

>You are given two strings ‘s1’ and ‘s2’.   
Return the longest common subsequence of these strings.   
If there’s no such string, return an empty string. If there are multiple possible answers, return any such string.  
Note:
Longest common subsequence of string ‘s1’ and ‘s2’ is the longest subsequence of ‘s1’ that is also a subsequence of ‘s2’. A ‘subsequence’ of ‘s1’ is a string that can be formed by deleting one or more (possibly zero) characters from ‘s1’.


```cpp  
string findLCS(int n, int m,string &s1, string &s2){
	// Write your code here.	
	vector<vector<string>>dp(n+1,vector<string>(m+1,""));
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			if(s1[i-1]==s2[j-1]){
				string t="";
				t+=dp[i-1][j-1];
				t+=s1[i-1];
				dp[i][j]=t;
			}else{
				if(dp[i-1][j].size()>dp[i][j-1].size()){
					dp[i][j]=dp[i-1][j];
				}else{
					dp[i][j]=dp[i][j-1];
				}
			}
		}
	}
	// for(auto i:dp){
	// 	for(auto j:i){
	// 		cout<<j<<' ';
	// 	}
	// 	cout<<endl;
	// }
	return dp[n][m];
}
```

```cpp  
string findLCS(int n, int m,string &s1, string &s2){
	// Write your code here.	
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
    