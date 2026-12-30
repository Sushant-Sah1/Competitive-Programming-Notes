# Strange Test
[1632C](https://codeforces.com/problemset/problem/1632/C) | Rating: 1600 | Status: solved | `#expression` `#bit-manipulation`

**Topics**
- [Expression](../Topics/Expression.md): write total operations as an expression and minimize it
- [Bit Manipulation](../Topics/Bit-Manipulation.md): make B bit by bit from the highest bit

## Problem
Given a<b. Operations: a++, b++, a=a|b. Minimum operations to make them equal. b<=1e6.

## Logic flow
- without the 3rd operation answer is b-a
- c=a|b gives c>=a and c>=b, so after it only b++ is useful. So the 3rd operation is used at most 1 time
- let a become A and b become B before the 3rd operation, then
    - total = (A-a)+(B-b)+1+((A|B)-B) = (A+(A|B))+(1-a-b)
- (1-a-b) is constant, so minimize (A+(A|B))
- iterate A from a to b. For each A make B from highest to lowest bit:
    - A is 0 and b is 1, set B 1
    - A is 1 and b is 1, set B 1
    - A is 0 and b is 0, set B 0
    - A is 1 and b is 0, set B 1 and stop

## Another way, O(b)
Answer is the minimum of
- b-a
- (operations to make a a submask of b)+1, iterate i from a to b and check `(i&b)==i`
- (operations to make b a supermask of a)+1, iterate i from b to 2*b and check `(i&a)==a`

Fixed: the old note had `i&b==i` in the last one also.

## What went wrong
2 WA on test 2: only compared the lower bits of a and b. For a=4, b=6 it gives 2, but answer is 1.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/99442): same expression and same bit cases.

<details><summary><b>Code</b> (your accepted code, debug lines removed)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(){
    ll a;cin>>a;
    ll b;cin>>b;
    ll ans=max(a,b)-min(a,b);
    if(a>=b){
        cout<<ans<<endl;
        return;
    }
    ll con=(1-a-b);
    for(ll i=a;i<=b;i++){
        ll B=0;
        for(ll j=30;j>=0;j--){
            if((((i>>j)&1)!=0) && (((b>>j)&1)!=0)){
                B+=(1<<j);
            }else if((((i>>j)&1)==0) && (((b>>j)&1)!=0)){
                B+=(1<<j);
            }else if((((i>>j)&1)!=0) && (((b>>j)&1)==0)){
                B+=(1<<j);
                break;
            }
        }
        ans=min(ans,(i+(i|B)+con));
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
