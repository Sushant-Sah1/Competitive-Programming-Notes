# Product Positive
Practice contest (link not saved) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** find a small position where the next player loses, and try to reach it in your **first move**.

<!-- used:start -->
**Used in**
- [Games / Game Theory](../Topics/Games/Games/Questions.md#reach-the-losing-position-in-one-move): Reach the losing position in one move
<!-- used:end -->

## Statement
An array of 1 and -1. In a move delete a subarray with product 1. The one who can't move loses. Alice starts. Who wins? If it is Alice, also print her first move.

n<=2e5

## Full logic
1. A subarray has product 1 if it has an even number of -1.
2. **Losing position:** the empty array, or a single -1. No move is possible.
3. **Even number of -1:** the whole array has product 1. Alice deletes everything and wins.
4. **Odd number of -1:** the array can never become empty. The losing position to aim for is something like 1..1 -1 1..1 with **the same number of 1s on both sides**. From there, whatever the other one removes on one side, copy it on the other side. In the end only -1 is left.
5. Let l = number of 1s before the first -1, r = number of 1s after the last -1.
6. **Only one -1 and l==r:** it is already this position, Bob wins.
7. **Otherwise** Alice makes it in one move:
    - l>r: delete from position r+1 to the place just before the last -1. What stays: r ones, the last -1, r ones.
    - l<=r: delete from just after the first -1, and leave l ones at the end. What stays: l ones, the first -1, l ones.
8. The deleted part always has an even number of -1 (all except one).

**Example:** 1 -1 -1 -1 1. l=r=1. Keep 1 -1 ... 1: delete positions 3 to 4, and 1 -1 1 stays. Alice wins.

<details><summary><b>Code</b> (your code, checked with a brute force of the game)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(){
    long long n;cin>>n;
    vector<long long>a;
    long long cn=0;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        a.push_back(x);
        if(x==-1){
            cn++;
        }
    }
    if(cn%2==0){
        cout<<"Alice"<<endl;
        cout<<1<<' '<<n<<endl;
        return;
    }
    long long l=0,r=0;
    while(a[l]!=-1){
        l++;
    }
    while(a[n-1-r]!=-1){
        r++;
    }
    if(cn==1 && l==r){
        cout<<"Bob"<<endl;
    }else{
        cout<<"Alice"<<endl;
        if(l>r){
            cout<<(r+1)<<' '<<(n-r-1)<<endl;
        }else{
            cout<<(l+2)<<' '<<(n-l)<<endl;
        }
    }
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
