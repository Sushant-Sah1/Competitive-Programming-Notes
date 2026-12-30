# Cards Partition
[2018A](https://codeforces.com/problemset/problem/2018/A) | Rating: 1600 | Status: solved

> [!IMPORTANT]
> **Main object:** fix the deck size s and write what must be true for it: enough decks for the most frequent card, and the total must be reachable.

<!-- used:start -->
**Used in**
- [Greedy / Greedy](../Topics/Greedy/Greedy/Questions.md#fix-the-answer-and-write-the-conditions): Fix the answer and write the conditions
<!-- used:end -->

## Statement
a[i] cards of type i, and you can buy at most k more of any type. Put all the cards in decks of the same size, with no two same cards in one deck. Find the max deck size.

n<=2e5, a[i]<=1e10, k<=1e16

## Full logic
1. A deck has different cards, so its size is at most n.
2. Say the size is s and there are D decks. What is needed:
    - each deck has at most one card of a type, so **D>=max(a)**
    - total cards = D*s, and it is between sum and sum+k. So **sum <= D*s <= sum+k**
3. These are also enough: with D>=max count and the total D*s, place the cards of each type one after another in the decks in a circle. The same type never comes twice in a deck.
4. More decks is only better for the first condition. So take D=(sum+k)/s, the most possible, and check D*s>=sum and D>=max(a).
5. Try s = n, n-1, ... and stop at the first one that works. s=1 always works.

**Example:** 3 2 2, k=1. sum=7. s=3: D=8/3=2, 2*3=6<7 no. s=2: D=4, 8>=7 and 4>=3 yes. Answer 2.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/134420): same.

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
    long long n;cin>>n;
    long long k;cin>>k;
    vector<long long>a;
    long long maxi=0,sum=0;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        sum+=x;
        maxi=max(maxi,x);
        a.push_back(x);
    }
    long long ans=n;
    while(true){
        long long decks=(sum+k)/ans;
        if(decks*ans>=sum && decks>=maxi){
            break;
        }
        ans--;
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
