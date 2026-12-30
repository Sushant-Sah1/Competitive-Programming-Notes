# Strange Test
[1632C](https://codeforces.com/problemset/problem/1632/C) | Rating: 1600 | Status: solved

> [!IMPORTANT]
> **Main object:** OR never makes a number smaller, so the OR operation is used at most once. Then write the total operations as an expression and make it minimum.

<!-- used:start -->
**Used in**
- [Bitwise / Bitwise Basics](../Topics/Bitwise/Basics/Questions.md#build-the-number-bit-by-bit-from-the-highest-bit): Build the number bit by bit from the highest bit
- [Bitwise / OR](../Topics/Bitwise/OR/Questions.md#or-never-makes-a-number-smaller): OR never makes a number smaller
- [Maths / Expression](../Topics/Maths/Expression/Questions.md#write-the-cost-remove-the-constant-part): Write the cost, remove the constant part
<!-- used:end -->

## Statement
Given a<b. Operations: a++, b++, a=a|b. Find the minimum operations to make them equal.

b<=1e6

## Full logic
1. Without the OR operation the answer is b-a.
2. After a=a|b we have a>=b, and only b++ is useful. So OR is used at most 1 time.
3. Let a become A and b become B before using OR. Then
    - total = (A-a)+(B-b)+1+((A|B)-B) = (A+(A|B))+(1-a-b)
4. (1-a-b) is constant, so minimize `A+(A|B)`.
5. Try every A from a to b. A does not need to cross b, as both terms only become bigger.
6. For each A make the best B (B>=b) bit by bit, from highest to lowest:

    | A | b | B |
    |---|---|---|
    | 0 | 1 | 1 |
    | 1 | 1 | 1 |
    | 0 | 0 | 0 |
    | 1 | 0 | 1 and stop |

    In the last case B is already bigger than b, so the lower bits can be 0. And that bit is free, because A has it on already.
7. Answer = minimum of b-a and all of these.

**Example:** a=4, b=6. 4|6=6=b, so just 1 operation. Without OR it is 2.

## Another way, O(b)
Answer is the minimum of
- b-a
- (operations to make a a submask of b)+1, iterate i from a to b and check `(i&b)==i`
- (operations to make b a supermask of a)+1, iterate i from b to 2*b and check `(i&a)==a`

Fixed from the old note: it had `i&b==i` in the last one also.

## What went wrong
2 WA on test 2: only compared the lower bits of a and b. For a=4, b=6 it gives 2, but the answer is 1.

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
