# Problem about GCD
[2043D](https://codeforces.com/problemset/problem/2043/D) | Rating: 1800 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** divide by G so that we need two coprime numbers far apart. Coprime ones are always near the ends, so brute force from the ends, and **stop when it can't get better**.

<!-- used:start -->
**Used in**
- [Maths / GCD](../Topics/Maths/GCD/Questions.md#divide-by-the-gcd-and-look-for-coprimes): Divide by the gcd and look for coprimes
- [Problem Solving / Pruning Cases](../Topics/Problem-Solving/Pruning/Questions.md#stop-when-it-cant-get-better): Stop when it can't get better
<!-- used:end -->

## Statement
Given l, r, G. Find A<=B in [l,r] with gcd(A,B)=G and the biggest B-A. If there are many, the smallest A.

l, r, G<=1e18, 1e3 tests

## How to identify
- 1e18 so no loop over the numbers. But a random pair of numbers is coprime very often (about 60%), so the answer is very near to the ends

## Full logic
1. A and B are multiples of G. Write A=G*p and B=G*q, then we need gcd(p,q)=1.
2. p starts from x=ceil(l/G), q ends at xn=floor(r/G). If there is no multiple in the range: -1 -1.
3. If gcd(x,xn)=1 the ends are the answer.
4. Otherwise try p = x, x+1, x+2... and for each p go q = xn, xn-1... till they are coprime. Keep the best distance.
5. **Pruning:** the next p is bigger than the best one's p. So if q is already smaller than the best q, the distance can only be smaller. Stop this loop.
6. The coprime pair is always found within a few tens of steps, so p till x+53 is enough.
7. As p increases, only a strictly better distance replaces the answer, so the smallest A stays.

**Example:** l=4, r=8, G=2. p from 2, q till 4. gcd(2,4)=2. p=2, q=3 distance 1. p=3, q=4 distance 1, not better. Answer 4 6.

## What went wrong
The logic was right but it gave TLE many times, because the inner loop kept running even when it couldn't give a better answer. One break fixed it.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/137801): same, it tries the pairs in order of decreasing distance and stops at the first coprime one.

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
    long long l;cin>>l;
    long long r;cin>>r;
    long long g;cin>>g;
    long long a=((l+(g-1))/g)*g;
    if(a>r){
        cout<<-1<<' '<<-1<<endl;
        return;
    }else{
        long long b=(r/g)*g,x=a/g,xn=b/g;
        long long ans=LLONG_MIN,acur=-1,bcur=-1;
        if(x==1 || gcd(x,xn)==1){
            cout<<g*x<<' '<<g*xn<<endl;
            return;
        }
        for(int i=0;i<=53;i++){
            long long xb=x+i,t=xn;
            if(xb<=xn){
                long long xe=(t/xb)*xb;
                while(xb<=t && xe-1<=t){
                    if(gcd(xb,t)==1 && ans<(t-xb)){
                        ans=t-xb;
                        acur=xb;
                        bcur=t;
                        break;
                    }
                    t--;
                    if(t<bcur){
                        break;
                    }
                }   
            }else{
                break;
            }
        }
        if(acur==-1){
            cout<<-1<<' '<<-1<<endl;
        }else{
            cout<<g*acur<<' '<<g*bcur<<endl;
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
