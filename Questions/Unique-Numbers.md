# Unique Numbers (1 and 2)
Classic | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** `x^x=0`, so XOR of everything removes all the pairs. For two unique numbers, split the array using a bit where they differ.

<!-- used:start -->
**Used in**
- [Bitwise / XOR](../Topics/Bitwise/XOR/Questions.md#same-numbers-cancel): Same numbers cancel
<!-- used:end -->

## Statement
1. Every number comes twice except one. Find it.
2. Every number comes twice except two of them. Find both, without extra space.

## Full logic
**One unique number:** XOR everything. Pairs become 0 and only the unique one is left.

**Two unique numbers a and b:**
1. XOR everything. Pairs cancel, so we get txor = a^b.
2. a and b are different, so txor has at least one bit on. At this bit one of them has 1 and the other has 0.
3. Find the lowest such bit (LSB) and split the array: numbers with this bit on, and numbers with it off.
4. a and b go to different groups. Both copies of any other number go to the same group.
5. So each group is now the "one unique number" question. XOR each group.

**Example:** 1 1 2 2 3 4 4 7. txor = 3^7 = 4 (100), so the bit is 2. Group with the bit: 4 4 7 gives 7. Group without: 1 1 2 2 3 gives 3.

<details><summary><b>Code</b> (two unique numbers, your code with input added)</summary>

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
    vector<ll>v;
    ll txor=0;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        v.push_back(x);
        txor=txor^x;
    }
    ll LSB=0;
    while(true){
        if(((txor>>LSB)&1)==1){
            break;
        }else{
            LSB++;
        }
    }
    ll x=0,y=0;
    for(auto i:v){
        if(((i>>LSB)&1)==1){
            x=x^i;
        }else{
            y=y^i;
        }
    }
    cout<<x<<' '<<y<<endl;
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
