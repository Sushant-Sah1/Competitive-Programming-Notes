# Bitmasking

[Questions for this](Questions.md) | [Home](../../../README.md)

New to bits? Read [Bitwise Basics](../Basics/Theory.md) first.

## What is a mask
A number whose bits tell "which things do I have". With 3 things, mask 101 means I have thing 0 and thing 2.

With B things there are 2^B masks, from 0 to 2^B-1. So looping over the numbers 0 to 2^B-1 is the same as looping over every possible group of things. For 7 bits that is only 128.

## Useful checks
- mask m has thing j: `((m>>j)&1)==1`
- mask m has everything that need has: `(need&m)==need`
- add everything of x into m: `m|x`

## Template: least elements to get each OR
Here "things" are the bits. For each mask, find the least number of elements whose OR is exactly that mask.

Like knapsack: for each element and each mask j which is already possible, taking the element takes us to `j|x` with one more element.
```cpp
ll sizeval=128;   // values are less than 2^7
vector<bool>avail(sizeval,false);
vector<ll>minreq(sizeval,LLONG_MAX);
for(auto x:a){
    for(int j=0;j<sizeval;j++){
        if(avail[j]){
            avail[j|x]=true;
            minreq[j|x]=min(minreq[j|x],1+minreq[j]);
        }
    }
    avail[x]=true;
    minreq[x]=min(minreq[x],1LL);
}
```
- `avail[j]`: is the OR j possible
- `minreq[j]`: least elements for it
- same value twice is useless in OR, so put the distinct values only. Then n becomes at most 128 also.

**Use case:** a = 1 2 4 3 (001, 010, 100, 011)
- minreq[3]=1, just take 3
- minreq[7]=2, take 3 and 4 (instead of 1,2,4)

To find the least elements which **cover** some bits (extra bits are fine), take the minimum of minreq over all masks which contain them:
```cpp
ll minia=LLONG_MAX;
for(ll i=1;i<sizeval;i++){
    if((need&i)==need){
        minia=min(minia,minreq[i]);
    }
}
```

## What to look for
- values are very small (less than 2^7, 2^10) but n is big. Loop over the values, not the elements.
- number of things is small (around 20 or less) and every group of them has to be tried

## Ideas and their questions
<!-- ideas:start -->
- [Least elements needed to cover some bits](Questions.md#least-elements-needed-to-cover-some-bits): Drama
<!-- ideas:end -->
