# Cost of a Bracket Sequence
[2233C](https://codeforces.com/problemset/problem/2233/C) | Rating: 1400 | Status: solved

> [!IMPORTANT]
> **Main object:** after matching with a stack, the unmatched ones always look like `)))(((`. Removing a matched bracket helps only if no free bracket can take its place.

<!-- used:start -->
**Used in**
- [Stack and Set / Stack](../Topics/Stack-and-Set/Stack/Questions.md#matching-brackets): Matching brackets
<!-- used:end -->

## Statement
Cost = length of the longest regular bracket subsequence. Remove at most k characters to make the cost as small as possible. Print which ones are removed.

n<=5000

## Full logic
1. Match the brackets with a stack. The matched ones are the longest regular subsequence.
2. The ones left are first some `)` and then some `(`. Never a `(` before a `)`, or they would match.
3. If we remove a matched `(`, its `)` is free now. If there is an unmatched `(` somewhere before this `)`, it takes the place, and the cost doesn't change. **Wasted.**
4. So the position of the first unmatched `(` is important:
    - **before it:** remove the matched `(`. There is no free `(` on the left, so the pair is really lost.
    - **after it:** remove the matched `)`. All the unmatched `)` are on the left of it, so nobody can take its place.

    ![the free one takes the place](../images/2233C-1.png)

5. Each such removal reduces the cost by 2. Go from left to right till k are used.

**Example:** `((())`, k=1. The first `(` is unmatched. So remove a `)`: `((()`, cost 2. Removing a `(` gives `(())` with cost 4, no change.

## What went wrong
- thought that deleting any matched bracket reduces the cost. A free one can take its place.
- WA only because of the output: the answer is a string, and spaces were printed between the digits.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/154371): remove x opening brackets from the left and k-x closing brackets from the right, and try every x. O(n^2). The stack way is O(n).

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
    ll k;cin>>k;
    string s;cin>>s;
    stack<ll>st;
    vector<ll>stat(n); // -1 ->) 0->rbs  1->(
    for(int i=0;i<n;i++){
        if(!st.empty()){
            if(s[i]==')'){
                if(s[st.top()]=='('){
                    stat[i]=0;
                    stat[st.top()]=0;
                    st.pop();
                }else{
                    st.push(i);
                }
            }else{
                st.push(i);
            }
        }else{
            st.push(i);
        }
    }
    while(!st.empty()){
        if(s[st.top()]==')'){
            stat[st.top()]=-1;
        }else{
            stat[st.top()]=1;
        }
        st.pop();
    }
    vector<bool>ans(n,false);
    bool tr=true;
    for(int i=0;i<n;i++){
        if(k<=0){
            break;
        }
        if(stat[i]==1){
            tr=false;
        }else if(stat[i]==0){
            if(s[i]=='(' && tr){
                ans[i]=true;
                k--;
            }else if(s[i]==')' && !tr){
                ans[i]=true;
                k--;
            }
        }
    }
    for(auto i:ans){
        cout<<i;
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
