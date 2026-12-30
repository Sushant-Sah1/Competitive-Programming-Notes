# diss_quack and Array Game
[2246D](https://codeforces.com/problemset/problem/2246/D) | Rating: 1900 | Status: solved

> [!IMPORTANT]
> **Main object:** Bob can always break the group halving by bringing an odd element to the front. So Alice saves moves only while **all** elements are even together.

<!-- used:start -->
**Used in**
- [Games / Game Theory](../Topics/Games/Games/Questions.md#only-what-is-shared-by-all-can-be-saved): Only what is shared by all can be saved
<!-- used:end -->

## Statement
Before the game Alice can add 1 to any element, each costs one move. Then each turn: Bob swaps any two elements. Alice, if a[1] is even, halves the whole even prefix at once, otherwise she subtracts 1 from a[1]. Elements which become 0 are removed. Alice wants the least total moves, Bob the most.

n<=1e5, a[i]<=1e5

## Full logic
1. **One element alone:** to remove x, she subtracts 1 for each 1 bit, and halves once for each bit except the last. cost(x) = (number of 1 bits) + (number of bits) - 1.
2. **Many elements:** if there is an odd one, Bob puts it (or puts an even one with an odd one after it) so that Alice's halving touches only one element. So nothing is shared, and the total is the sum of cost(x).
3. If **all** are even, whatever Bob does, Alice halves all n at once. That is 1 move in place of n, so n-1 moves are saved. It works as many times as all are even together: the least number of trailing zeros, call it k. Saved k*(n-1).
4. **Additions before the game:** choose k, and round every element up to a multiple of 2^k. Total = additions + sum of cost - k*(n-1). Try every k from 0 to 20.
5. A few more additions on a single element can also help: 15 costs 4+3=7, but 16 costs 1+4=5 with one addition, so 6. For small k the code tries up to 20 more additions for each element. For big k rounding up already does it.
6. TC = O(20 * n * small).

**Example:** 2 2 2 2. cost(2)=2, total 8, k=1 so saved 3. Answer 5.

## What went wrong
Your code tried k from 1. Then `15 1` gives 8, but the answer is 7: add 1 to the 15 only, and nothing is shared (k=0). The tests don't have it, a brute force of the game found it. Below it starts from 0.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/155143): same cost, and tries every common power of 2.

<details><summary><b>Code</b> (your code with k from 0 and the cost in a function, checked with a brute force)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

ll cost(ll x){
    // halvings + subtractions to remove x alone
    ll c=0;
    while(x>0){
        c++;
        if(x%2==1){
            c++;
        }
        x=x/2;
    }
    return c-1;
}

void f(){
    long long n;cin>>n;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    ll ans=LLONG_MAX,p=1;
    for(int suf=0;suf<=20;suf++){
        // make everything a multiple of p=2^suf
        ll cur=0;
        for(auto i:a){
            ll t=i,x=i%p;
            if(x!=0){
                t=i+(p-x);
                cur+=(p-x);
            }
            if(suf<=5){
                // a few more additions can also help, like 15 -> 16
                ll temp=LLONG_MAX;
                for(ll j=0;j<=20;j++){
                    temp=min(temp,j+cost(t+j));
                }
                cur+=temp;
            }else{
                cur+=cost(t);
            }
        }
        cur-=(n-1)*suf;
        ans=min(ans,cur);
        p=p*2;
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
