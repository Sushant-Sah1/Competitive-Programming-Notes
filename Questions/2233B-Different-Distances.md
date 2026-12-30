# Different Distances
[2233B](https://codeforces.com/problemset/problem/2233/B) | Rating: 900 | Status: solved

> [!IMPORTANT]
> **Main object:** solve it for n=2 and n=3 by hand. Any bigger n is made by joining these blocks, as they don't affect each other.

<!-- used:start -->
**Used in**
- [Greedy / Constructive Algorithms](../Topics/Greedy/Constructive/Questions.md#solve-small-blocks-and-join-them): Solve small blocks and join them
<!-- used:end -->

## Statement
Make an array of size 4n where each of 1 to n comes exactly 4 times. For each number, the 3 distances between its neighbouring copies must be different.

n<=200, n>=2

## Full logic
1. The condition of a number is only about its own copies. So if a block has all the copies of its numbers, joining blocks one after another breaks nothing.
2. **Block of 2 numbers:** a b a a b b a b
    - a at 1 3 4 7: distances 2 1 3
    - b at 2 5 6 8: distances 3 1 2

    ![distances in the block of 2](../images/2233B-1.png)

3. **n is even:** use this block for (1,2), (3,4), (5,6)...
4. **n is odd:** one block of 3 numbers, and the rest in blocks of 2. The block of 3: a a b a b c a c b b c c (it is also in the statement)
    - a: 1 2 3, b: 2 4 1, c: 2 3 1

**Example:** n=5 = the block of (1,2,3) and then the block of (4,5).

## Editorial
[Tutorial](https://codeforces.com/blog/entry/154371): same blocks. Another way is to shuffle randomly till it works.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void thf(ll a,ll b,ll c){
    vector<ll>x={a,a,b,a,b,c,a,c,b,b,c,c};
    for(auto i:x){
        cout<<i<<' ';
    }
}

void twf(ll a,ll b){
    vector<ll>x={a,b,a,a,b,b,a,b};
    for(auto i:x){
        cout<<i<<' ';
    }
}

void f(){
    ll n;cin>>n;
    if(n%2==1){
        thf(1,2,3);
        for(int j=5;j<=n;j+=2){
            twf(j-1,j);
        }
    }else{
        for(int j=2;j<=n;j+=2){
            twf(j-1,j);
        }
    }
    cout<<endl;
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
