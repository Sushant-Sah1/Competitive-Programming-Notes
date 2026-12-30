# Seek the Truth
[2222E](https://codeforces.com/problemset/problem/2222/E) | Rating: 2000 | Status: solved

> [!IMPORTANT]
> **Main object:** to find which operation (AND, OR, XOR) is hidden, put in 0 and "all bits on". These two inputs make them behave differently.

<!-- used:start -->
**Used in**
- [Bitwise / Bitwise Basics](../Topics/Bitwise/Basics/Questions.md#use-0-and-all-bits-on-to-tell-and-or-xor-apart): Use 0 and all bits on to tell AND, OR, XOR apart
<!-- used:end -->

## Statement
Interactive. A hidden c (1<=c<=2^n-1) and a hidden k decide f(x):
- k=1: f(x)=x&c
- k=2: f(x)=x|c
- k=3: f(x)=x^c

You choose the first number of a set S. Then in at most n+3 interactions:
- `I x`: put f(x) in S, get the size of S
- `Q y`: get how many numbers in S are >=y

Find k and c. n<=60

## Full logic
Let q = 2^n-1 (all bits on).

| x | AND | OR | XOR |
|---|---|---|---|
| 0 | 0 | c | c |
| q | c | q | q^c (c with bits flipped) |

1. Start S with 0, then do `I 0`.
2. **Size stays 1:** f(0) was 0, so it is AND (k=1). Do `I q`, which puts c in S.
3. **Size becomes 2:** it is OR or XOR, and c is already in S.
4. In both cases S = {0,c}. Find c bit by bit from the highest bit: add the bit to the guess and ask `Q guess`. If the count is 0 then c is smaller than the guess, so remove that bit. This takes n queries. (0 is never counted because guess>=1)
5. For OR or XOR, do `I q`:
    - **size becomes 3:** ask `Q q`. If the count is 1 then q is in S, so it is OR. Else it is XOR.
    - **size stays 2:** this only happens when c=q. OR gives q which is already there, XOR gives 0 which is also already there. So do `I 1`: OR gives q again (size 2), XOR gives q^1 which is new (size 3).
6. Total for OR and XOR = 1+n+1+1 = n+3.

## What went wrong
WA on test 2: the case c=q (all bits on) was missed. Before the fix, `Q q` was always used to choose between OR and XOR, but if c=q then q is in S for both.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/153275): same idea.

<details><summary><b>Code</b> (your accepted code, one extra insert removed)</summary>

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
    long long response;
    long long p=1,q=1;
    long long k=0,c=0;
    for(int i=0;i<n-1;i++){
        p=p*2;
        q+=p;
    }
    cout<<0<<endl;
    cout<<"I "<<0<<endl;
    cin>>response;
    if(response==1){
        k=1;
        cout<<"I "<<q<<endl;
        cin>>response;
        for(int i=0;i<n;i++){
            c+=p;
            cout<<"Q "<<c<<endl;
            cin>>response;
            if(response==0){
                c-=p;
            }
            p=p/2;
        }
    }else{
        for(int i=0;i<n;i++){
            c+=p;
            cout<<"Q "<<c<<endl;
            cin>>response;
            if(response==0){
                c-=p;
            }
            p=p/2;
        }
        cout<<"I "<<q<<endl;
        cin>>response;
        if(response==2){
            cout<<"I "<<1<<endl;
            cin>>response;
            if(response==2){
                k=2;
            }else{
                k=3;
            }
        }else{
            cout<<"Q "<<q<<endl;
            cin>>response;
            if(response==1){
                k=2;
            }else{
                k=3;
            }
        }
    }
    cout<<"A "<<k<<' '<<c<<endl;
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
