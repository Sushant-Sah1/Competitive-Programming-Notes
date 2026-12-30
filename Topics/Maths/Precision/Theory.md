# Precision

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Decimals lose accuracy. 0.1+0.2 isn't exactly 0.3 in the computer. So two equal fractions may look different, and close ones may be compared wrong.

So we keep the exact numbers: **store the fraction as a pair {num,den}**, and never divide.

## Compare two fractions
a/b < c/d is the same as `a*d<c*b`, when b and d are positive.

If one of them is negative the sign flips. So first make both denominators positive, or handle the signs separately.
```cpp
struct fraction
{
    long long num;
    long long den;

    bool operator<(const fraction& other) const{
        return num*other.den<den*other.num;
    }
};
```
With this it can be used in sort, map, set and lower_bound. The same with pairs and a cmp function:
```cpp
bool cmp(pair<ll,ll>a,pair<ll,ll>b){
    return a.first*b.second<a.second*b.first;
}
```
**Use case:** 1/3 and 2/5. 1*5=5 and 2*3=6. 5<6 so 1/3 is smaller.

## Keep in mind
- a*d must fit in long long. 1e9*1e9=1e18 fits, the limit is about 9e18.
- 1/2 and 2/4 are the **same key** in a map or set. So the second one is not inserted. If every fraction has to be counted, add to its count or use a vector.
- upper_bound and lower_bound need the same cmp as the sort

## Very large numbers
Sometimes the number itself is too big to store, like 3*2^500. Store it in another form (odd part, number of 2s). And if it is already bigger than everything it will be compared with, the exact value isn't needed.

## What to look for
- the condition has a division, or can be written as b[x]/b[y] > a[j]/a[i]
- the values can grow without a limit, but only the comparison matters

## Ideas and their questions
<!-- ideas:start -->
- [Compare fractions as pairs](Questions.md#compare-fractions-as-pairs): Zhily and Barknights, Parabola Independence
- [Number too big to store](Questions.md#number-too-big-to-store): Yet Another Real Number Problem
<!-- ideas:end -->
