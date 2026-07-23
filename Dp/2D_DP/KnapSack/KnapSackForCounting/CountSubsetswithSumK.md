# [Count Subsets with Sum K](https://www.naukri.com/code360/problems/count-subsets-with-sum-k_3952532?leftPanelTabValue=PROBLEM)  

>You are given an array 'arr' of size 'n' containing positive integers and a target sum 'k'.



Find the number of ways of selecting the elements from the array such that the sum of chosen elements is equal to the target 'k'.



Since the number of ways can be very large, print it modulo 10 ^ 9 + 7.



```cpp  
int findWays(vector<int>& arr, int k)
{
	// Write your code here.
	int mod=1e9+7;
	int n=arr.size();
	vector<int>dp(k+1,0);
	dp[0]=1;
	for(int i=0;i<n;i++){
		for(int j=k;j>=arr[i];j--){
			dp[j]=(dp[j]+dp[j-arr[i]])%mod;
		}
	}
	return dp[k];
}

```