# Dominos are fun
[Group contest 696453 I](https://codeforces.com/group/NpnwJNnkjM/contest/696453/problem/I) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** don't place the dominos one by one. Join two of the same type into a 2x2 square, and fill the board with squares.

<!-- used:start -->
**Used in**
- [Greedy / Constructive Algorithms](../Topics/Greedy/Constructive/Questions.md#solve-small-blocks-and-join-them): Solve small blocks and join them
<!-- used:end -->

## Statement
Fill an n x m board (n*m is even) with dominos so that exactly k are horizontal and the others are vertical. Is it possible?

n, m<=100

## Full logic
1. h=k horizontal, v=n*m/2-k vertical. Two horizontal ones make a 2x2 square, and also two vertical ones.
2. **n and m both even:** the board is made of 2x2 squares. So it needs h even and v even.
3. **n is odd (m is even):** in a column, vertical ones cover an even number of cells, so one full row must be horizontal: m/2 of them. Use h-m/2, then the remaining board is even x even. Again h and v must be even.

    ![squares and one full row](../images/696453I-1.png)

4. **m is odd (n is even):** the same with one full column of vertical ones: v-n/2.
5. If h (or v) is not enough for that row (column): No.

**Example:** n=3, m=2, k=3: h=3, v=0. One row uses 1, so h=2 and v=0, both even. Yes.

## Keep in mind
It is a variation of the chessboard problem and of filling a box with 1x1x4 rods. Don't think of each piece separately, combine them into a bigger part and see if the parts fit.

<details><summary><b>Code</b> (your code, passes the samples)</summary>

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
    ll m;cin>>m;
    ll k;cin>>k;
    ll x=(n*m)/2;
    ll h=k,v=(x-k);
    if(n%2==0 && m%2==0){
        if(h%2==0 && k%2==0){
            cout<<"Yes"<<endl;
            return;
        }
    }else if(n%2==1){
        if(h>=(m/2)){
            h-=(m/2);
            if(h%2==0 && v%2==0){
                cout<<"Yes"<<endl;
                return;
            }
        }
    }else if(m%2==1){
        if(v>=(n/2)){
            v-=(n/2);
            if(h%2==0 && v%2==0){
                cout<<"Yes"<<endl;
                return;
            }
        }
    }
    cout<<"No"<<endl;
    return;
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
