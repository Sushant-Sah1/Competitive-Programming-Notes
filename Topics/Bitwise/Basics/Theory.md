# Bitwise Basics

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is a bit
A number is stored in binary. Each place is a bit, 0 (off) or 1 (on). Places are counted from the **right**, starting from 0, and bit j is worth 2^j.

```
13 = 1 1 0 1
     8 4 2 1      8+4+1 = 13
bit  3 2 1 0
```

## The operations
Each one works on every bit separately. a=12 (1100), b=10 (1010):

| Operation | Rule for one bit | Result |
|---|---|---|
| `a&b` AND | 1 if both are 1 | 1000 = 8 |
| `a\|b` OR | 1 if any one is 1 | 1110 = 14 |
| `a^b` XOR | 1 if they are different | 0110 = 6 |
| `a<<1` left shift | all bits move left, same as *2 | 11000 = 24 |
| `a>>1` right shift | all bits move right, same as /2 | 110 = 6 |

## Template
```cpp
// check if bit j is on
if(((x>>j)&1)==1){
    cout<<"on"<<endl;
}

// turn on bit j
x=(x|(1LL<<j));

// check if a is a submask of m (a uses only the bits which m has)
if((a&m)==a){
    cout<<"submask"<<endl;
}
```

**Use case:** print the bits of x from the highest to the lowest.
```cpp
ll x=13;
for(int j=4;j>=0;j--){
    if(((x>>j)&1)==1){
        cout<<1;
    }else{
        cout<<0;
    }
}
cout<<endl;
// prints 01101
```

**Keep in mind**
- always put brackets: `i&b==i` runs as `i&(b==i)`, because `==` is done before `&`. Write `(i&b)==i`.
- `1<<j` is an int. For j>=31 use `1LL<<j`.

## Facts
- **Highest bit decides who is bigger.** 10000 is bigger than 01111, even when all the lower bits are on.
- `x|y = (x&y) + (x^y)`. Eg 12 and 10: 14 = 8 + 6.
- **Adding numbers** goes bit by bit with a carry. If many ones come at the same place, the carry can go many places ahead: 1+1+1+1 = 4 = 100, so this bit is 0, the next one gets nothing, and the one after that gets 1.
- **To make a bitwise value maximum,** get as many higher bits on as possible. A higher bit is always worth more than all the lower ones together.
- **Every number from 0 to x** can be made from the powers of 2 and the remainder. 13 = 1,2,4,6, and any number from 0 to 13 is a sum of some of these. Used in [multiple knapsack](../../DP/Knapsack/Theory.md).
- **Break the target into parts.** To make 11001 from f(x)+f(y)+f(z), give each one a part: f(x)=10000, f(y)=1000, f(z)=1. Also a part can be repeated and use the carry: to make 1101+1100, take f(x)=1100, f(y)=1100, f(z)=1.

## What to look for
- see the cases **bit by bit**, for each bit there are only 4 cases: 0 0, 0 1, 1 0, 1 1
- two values are being compared, or something has to be max/min: start from the **highest bit**
- choose a group so that its OR, AND or XOR is the smallest or biggest: split into has and not has by the highest bit, see [divide and conquer](../../Problem-Solving/Divide-and-Conquer/Theory.md)
- `a&m==a` in a question means "only use the bits of m"
- values up to 1e18 still have only 60 bits, so going over the bits is almost free

## Ideas and their questions
<!-- ideas:start -->
- [Build the number bit by bit from the highest bit](Questions.md#build-the-number-bit-by-bit-from-the-highest-bit): Strange Test, Learning Bitwise Operations
- [Each allowed bit can be used at most n times](Questions.md#each-allowed-bit-can-be-used-at-most-n-times): Test Generator
- [Use 0 and all bits on to tell AND, OR, XOR apart](Questions.md#use-0-and-all-bits-on-to-tell-and-or-xor-apart): Seek the Truth
<!-- ideas:end -->
