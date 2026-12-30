# OR

[Questions for this](Questions.md) | [Home](../../../README.md)

New to bits? Read [Bitwise Basics](../Basics/Theory.md) first.

## What it does
A bit of `a|b` is on if it is on in **any** of them. So OR can only turn bits on, never off.

```
a   = 1000 (8)
b   = 0111 (7)
a|b = 1111 (15)
```

## What you get from it
**1. OR never makes a number smaller.** `a|b>=a` and `a|b>=b`.

**2. OR has an upper limit.** If a,b<=n then `a|b<=2*n`.
- why: let the highest bit of n be 2^p. Then a and b have no bit above p, so `a|b` is at most 2^p+...+2+1 = 2*2^p-1, which is less than 2*n.
- eg n=10, a=8, b=7: a|b=15<=20

**3. OR of a prefix only grows.** Every new element can only turn more bits on. In the same way, the OR of the rest only shrinks as you move right.

**4. OR of many numbers changes only a few times.** Each change turns on a new bit, so for 7 bits it can change at most 7 times.

## Template
OR of all, and for each bit how many elements have it.
```cpp
ll tor=0;
vector<ll>bithas(8,0);
for(auto i:a){
    tor=tor|i;
    for(int j=0;j<8;j++){
        if(((i>>j)&1)==1){
            bithas[j]++;
        }
    }
}
```

**Use case:** a = 6 10 3 (0110, 1010, 0011)
- tor = 1111 = 15
- bithas[0]=1, bithas[1]=3, bithas[2]=1, bithas[3]=1
- so only one element has bit 3. If you want bit 3 on one side only, you just need to move that one element.

## What to look for
- an expression with OR and something much bigger: use the limit 2*n to throw away most of the cases
- an operation `a=a|b`: after it a>=b, so see if using it again makes any sense
- comparing the OR of two sides: find the highest bit where one side has it and the other doesn't

## Ideas and their questions
<!-- ideas:start -->
- [OR has a limit of 2n](Questions.md#or-has-a-limit-of-2n): Cobb
- [OR never makes a number smaller](Questions.md#or-never-makes-a-number-smaller): Strange Test
- [Prefix OR only grows, so find where it wins](Questions.md#prefix-or-only-grows-so-find-where-it-wins): Drama
<!-- ideas:end -->
