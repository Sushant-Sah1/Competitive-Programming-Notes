# Palindromic Distance
[Gym 106084 D](https://codeforces.com/gym/106084/problem/D) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** edit distance between the front part and the reversed back part. Every place can be the centre, and the centre can be a character or a gap.

<!-- used:start -->
**Used in**
- [DP / Matching Two Strings](../Topics/DP/Matching/Questions.md#insert-delete-replace): Insert, delete, replace
<!-- used:end -->

## Statement
Insert, delete or replace a character in one step. Find the least steps to turn s into some palindrome.

Sum of lengths<=3000

## How to identify
- a palindrome is not fixed here, but the left half and the right half must match each other
- insert, delete and replace on two sequences is edit distance

## Full logic
1. In a palindrome the front read from the left is the same as the back read from the right. So cut s into front and back, and make them equal.
2. dp[i][j] = least steps to match the first i characters (from the left) with the characters from j to n (from the right).
3. s[i]==s[j]: both match, `dp[i-1][j+1]`.
4. Not equal, 1 + min of
    - replace one of them: dp[i-1][j+1]
    - delete or give a partner to s[j]: dp[i][j+1]
    - delete or give a partner to s[i]: dp[i-1][j]
5. Inserting a partner and deleting cost the same, so they are one choice.
6. Base: nothing from the left, then all n+1-j of the right are removed. Same for the other side: dp[i][n+1]=i.
7. **Centre:** all characters have to be used in one side or be the middle one.
    - even length: front till i-1 and back from i. dp[i-1][i]
    - odd length: character i is in the middle and matches with itself. dp[i][i]
8. Answer = min over all i of both types. TC = O(n^2).

**Example:** hello. Replace h with o and delete e: ollo. Answer 2.

## What went wrong
- Took only one type of centre from the dp. Both of them are needed, the middle can be a character or between two characters.
- spent too much time in the contest on the transitions for insert, delete and replace. They are the same as in [Edit Distance](Edit-Distance.md), so know that one well

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(){
    string s;cin>>s;
    ll n=s.size();
    string t=s;
    reverse(t.begin(),t.end());
    vector<vector<ll>>dp(n+2,vector<ll>(n+2,0));
    for(int i=n+1;i>=0;i--){
        dp[0][i]=n+1-i;
        dp[i][n+1]=i;
    }
    ll ans=n;
    for(int i=1;i<=n;i++){
        for(int j=n;j>=i;j--){
            if(s[i-1]==s[j-1]){
                dp[i][j]=dp[i-1][j+1];
            }else{
                ll cur=LLONG_MAX;
                cur=min(cur,1+dp[i-1][j+1]);
                cur=min(cur,1+dp[i][j+1]);
                cur=min(cur,1+dp[i-1][j]);
                dp[i][j]=cur;
            }
        }
    }
    for(int i=0;i<=n+1;i++){
        ans=min(ans,dp[i][i]);
    }
    for(int i=1;i<=n+1;i++){
        ans=min(ans,dp[i-1][i]);
    }
    cout<<ans<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/dev/cp/input.txt", "r", stdin);
       freopen("C:/dev/cp/output.txt", "w", stdout);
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
</details>
