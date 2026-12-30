# New Rating
[2029C](https://codeforces.com/problemset/problem/2029/C) | Rating: 1700 | Status: solved

> [!IMPORTANT]
> **Main object:** every contest is in one of three phases, before the skipped part, inside it, or after it. Keep the best rating for each phase.

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#which-phase-are-we-in): Which phase are we in
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#when-greedy-cant-choose): When greedy can't choose
<!-- used:end -->

## Statement
Rating starts from 0. For each contest: a[i]>x means x increases by 1, a[i]<x means x decreases by 1, equal means no change. Choose one interval (not empty) and skip all its contests. Find the max final rating.

n<=3e5

## How to identify
- greedy for which part to skip didn't work, so go for dp
- the array is cut in 3 parts (normal, skipped, normal), so the part we are in can be the state
- you wrote in your code: similar to the Rabbits dp question

## Full logic
1. Let `func(x,a)` give the rating after one contest.
2. If x>=y then func(x,a)>=func(y,a) always. So a bigger rating now is never worse later. That is why for every state it is enough to keep only the **max** rating.
3. In the code there are 5 states. `|` is a contest which is taken and `.` is a skipped one:
    - 0 = `||||` nothing skipped till now
    - 1 = `....` everything skipped till now, so rating is 0
    - 2 = `..||` skipped from the start and now taking
    - 3 = `|..|` taken, skipped, now taking again
    - 4 = `||..` taken and now skipping
4. How they change at contest i:
    - 0: func(old 0)
    - 1: 0
    - 2: max of func(old 2), func(old 1)
    - 3: max of func(old 3), func(old 4)
    - 4: max of old 4, old 0 (rating doesn't change while skipping)
5. State 0 is not allowed at the end because at least one must be skipped. Answer = max of states 1, 2, 3, 4.

**Example:** 1 2 1 1 1 3 4. Skip the 3 ones in the middle: 0, 1, 2, then skip, then 3, 4. Answer 4.

## What went wrong
Tried greedy first. It doesn't work, because a part which reduces the rating now can still be needed later.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/133516): solution 2 is the same dp with 3 states: before, in and after the skipped part. Solution 1 is binary search on the final rating k: go from the back and find the least rating needed before each contest to end with >=k, then check if some prefix gives that much.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

long long func(long long x,long long ai){
    if(x>ai){
        x--;
    }else if(x<ai){
        x++;
    }
    return x;
}

void f(){
    long long n;cin>>n;
    vector<long long>a;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        a.push_back(x);
    }
    vector<vector<long long>>dp(n,vector<long long>(5,-1));
    // 0->|||  1->... 2->..||| 3->||...|| 4-> ||..
    dp[0][0]=1;
    dp[0][1]=0;
    dp[0][2]=0;
    dp[0][3]=0;
    dp[0][4]=0;
    for(int i=1;i<n;i++){
        dp[i][0]=func(dp[i-1][0],a[i]);
        dp[i][1]=0;
        dp[i][2]=max(func(dp[i-1][2],a[i]),func(dp[i-1][1],a[i]));
        dp[i][3]=max(func(dp[i-1][3],a[i]),func(dp[i-1][4],a[i]));
        dp[i][4]=max(dp[i-1][4],dp[i-1][0]);
    }
    cout<<max(max(dp[n-1][1],dp[n-1][2]),max(dp[n-1][3],dp[n-1][4]))<<endl;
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
