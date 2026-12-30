# Count Subsets With Sum K
[Code360](https://www.naukri.com/code360/problems/count-subsets-with-sum-k_3952532) | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** same as subset sum, but store the number of ways and add instead of true/false.

<!-- used:start -->
**Used in**
- [DP / Counting Ways (Knapsack)](../Topics/DP/Counting/Questions.md#ways-with-it--ways-without-it): Ways with it + ways without it
<!-- used:end -->

## Statement
Count the subsets of the array with sum exactly k, mod 1e9+7.

## Full logic
1. dp[j] = number of ways to make sum j with the elements till now. dp[0]=1, take nothing.
2. For each element x: ways without it are dp[j], and ways with it are dp[j-x]. So `dp[j]=dp[j]+dp[j-x]`.
3. Go j from k to down, so that dp[j-x] is still the old value and x is used only once.

**If there are zeros:** each 0 can be taken or not without changing the sum, so it doubles the ways. This 1D code handles it by itself, as j-0=j gives dp[j]+dp[j]. In a 2D code where j starts from 1, remove the zeros first and multiply by 2^(zeros).

<details><summary><b>Code</b></summary>

```cpp
int findWays(vector<int>& arr, int k)
{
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
</details>
