# [House Robbers](https://leetcode.com/problems/house-robber/description/)
- as standard subarray or subsequence dp , take or not take ;

>dp state is dp[i] is maximum value u can attain till ith index

- in take , we will just do a[indx]+dp[i-2] cuz we cant take adjacent elements
- in not take we will not be taking this element , because we want to maximize the we will just take dp[i-1]

- so transition is dp[i]=max(dp[i-1],a[i]+dp[i-2]);
```cpp
#include<iostream>
using namespace std;

int main(){
    ll n;cin>>n;
    vector<ll>a(n),dp(n+1,-1);
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    dp[0]=0;
    dp[1]=a[0];
    for(int i=1;i<=n;i++){
        dp[i]=max(dp[i-1],a[i-1]+dp[i-2]);
    }
    cout<<dp[n]<<endl;
}
```

# [House Robbers ii](https://leetcode.com/problems/house-robber-ii/description/)

- very similar to first question but here instead there is a circluar array .
- if we take first house cant take lest and vice versa
- for this just do same thing but once from 1 to n-1 and another time from 2 to n-2 and take maximum of these