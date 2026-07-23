## Maximum Subarray [https://codeforces.com/contest/1796/problem/D]

- notice k is small , can use dp

> AN IMPORTANT NOTE DURING SUBARRAY OR SUBSEQUENCE DP SOLUTION , WE TEND TO USE THE CONCEPT " ADD CURRENT ELEMENT TO PREVIOUS SUBARRAY/SUBSEQUENCE  OR START A NEW SUBARRAY/SUBSEQUENCE FROM THIS ELEMENT "

- dp state here is dp[i][j] , till ith index we have chosen j out of k assignments and with these what is the maximum subarray sum ending at this element.
- for translation dp[i-1][j] to dp[i][j]=> we can just add a[i]+x to prev subarray or just start a new subarray. either way not increasing chosen indexes and 

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key
 
/*
   WRITE OBSERVATIONS/FLOW OF LOGIC HERE  


   n^2, if x is -ve, 
   cant do normal for x=k cuz at 0 might as well just take all -x which is wrong , need to put k as x .

   I LOST TRACK OF DP STATE I WAS USING AND SPEND TOO MUCH TIME ON IT.

   DP[I][J]  , HAVING J PLACED TILL I WITH SUBARRAY CONTAING I , TILL I
//    USING KADANE IN TRANSALTION

    ALSO NOTE THAT IF AT N-1TH ELEMENT AND PLACED NO X AND REQUIRED TO PLACE K X, OBVIOUSLY , WONT DO.
*/

void f(){
    long long n;cin>>n;
    ll k;cin>>k;
    ll x;cin>>x;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    vector<ll>dp(k+1,LLONG_MIN);
    dp[0]=0;
    ll ans=0;
    for(int i=0;i<n;i++){
        vector<ll>tdp(k+1,LLONG_MIN);
        for(int j=0;j<=k;j++){
            if(dp[j]!=LLONG_MIN && (n-i-1)>=(k-j)){
                tdp[j]=max(tdp[j],max(dp[j],0LL)+(a[i]-x));
            }
        }
        for(int j=0;j<k;j++){
            if(dp[j]!=LLONG_MIN && (n-i-1)>=(k-j-1)){
                tdp[j+1]=max(tdp[j+1],max(dp[j],0LL)+(a[i]+x));
            }
        }
        dp=tdp;
        for(int j=0;j<=k;j++){
            if((n-i-1)>= (k-j)){
                ans=max(ans,dp[j]);
            }
        }
    }
    cout<<ans<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/Users/susha/Desktop/VSCODEFOLDER/input.txt", "r", stdin);
       freopen("C:/Users/susha/Desktop/VSCODEFOLDER/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    long long k;
    cin>>k;
    for(int i=0;i<k;i++){
        f();
    }
}
```