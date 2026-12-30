# Simons and Beating Peaks
[2205D](https://codeforces.com/problemset/problem/2205/D) | Rating: 1700 | Status: solved

> [!IMPORTANT]
> **Main object:** look at the finished array. It goes down, then up, so it has exactly one valley. Fix each element as this last valley.

<!-- used:start -->
**Used in**
- [Stack and Set / Stack](../Topics/Stack-and-Set/Stack/Questions.md#remove-what-can-never-be-useful-again): Remove what can never be useful again
- [Problem Solving / Problem Solving Techniques](../Topics/Problem-Solving/Techniques/Questions.md#start-from-the-finished-state): Start from the finished state
<!-- used:end -->

## Statement
A permutation. If a[i] is a peak (bigger than both neighbours), you can remove one of its **neighbours**. Do it till there is no peak. Find the least number of removals.

n<=5e5

## How to identify
- many ways to remove, and the order matters. So don't think of the process, think of how it ends
- "nearest bigger on the left/right" is a stack

## Full logic
1. No peak at the end means the array is `\`, `/` or `\/`. In all of them there is one lowest point, the valley.
2. A peak removes its neighbour, never itself. So a bigger element eats the smaller ones next to it.
3. Let a[i] be the final valley. On its left the array must go down till a[i]. So from i going left, only the ones which are bigger than everything between them and i can stay. The others are removed.

    ![valley 2 in 4 1 3 2 5](../images/2205D-1.png)

4. **Stack:** go from left to right. Before adding a[i], pop all the smaller ones. What is left in the stack are exactly the elements which stay on the left of i.
    - removed on the left = i - (stack size)
5. Popping is safe for the next elements also: a[i] is bigger and closer to them than the popped ones.
6. Same from the right. ans = min over i of (removed on the left + removed on the right). TC = O(n).

**Example:** 4 1 3 2 5. Valley 2: left keeps 3 and 4 (1 is removed), right keeps 5. Answer 1.

## What went wrong
First thought of the part between 2 peaks and which side to remove. It is harder to handle. Every such part has one valley, so going element by element is the same and simple.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/151310): the max is never removed, and one side of it goes away completely. Repeat it on the side which stays. This is a path in the cartesian tree, so the answer is n - (max depth).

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
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    vector<ll>prev(n,-1),next(n,-1);
    stack<ll>st;
    for(int i=0;i<n;i++){
        while(!st.empty()){
            if(st.top()<a[i]){
                st.pop();
            }else{
                break;
            }
        }
        prev[i]=(i-(ll)st.size());
        st.push(a[i]);
    }
    while(!st.empty()){
        st.pop();
    }
    for(int i=n-1;i>=0;i--){
        while(!st.empty()){
            if(st.top()<a[i]){
                st.pop();
            }else{
                break;
            }
        }
        next[i]=((n-1-i)-(ll)st.size());
        st.push(a[i]);
    }
    ll ans=n;
    for(int i=0;i<n;i++){
        ans=min(ans,prev[i]+next[i]);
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
