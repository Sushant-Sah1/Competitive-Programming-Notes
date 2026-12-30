# Bitwise Basics: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Build the number bit by bit from the highest bit](#build-the-number-bit-by-bit-from-the-highest-bit): Strange Test, Learning Bitwise Operations
- [Each allowed bit can be used at most n times](#each-allowed-bit-can-be-used-at-most-n-times): Test Generator
- [Use 0 and all bits on to tell AND, OR, XOR apart](#use-0-and-all-bits-on-to-tell-and-or-xor-apart): Seek the Truth
<!-- ideas:end -->

## Build the number bit by bit from the highest bit
**Idea:** to make the smallest or best number with some condition, decide each bit from the highest one. At each bit there are only 4 cases. Once you are already bigger, the rest of the bits are free.

### Strange Test
- need B>=b such that `A|B` is smallest
- where b has 1, B has 1. Where both have 0, B has 0
- where A has 1 and b has 0, put 1. A already has that bit so OR does not change, and B is now bigger than b, so stop

[Open the question](../../../Questions/1632C-Strange-Test.md)

### Learning Bitwise Operations
- penalty is OR-AND of k chosen numbers. A bit is in it only when some of them have it and some don't
- 2^x is bigger than all the lower bits together, so remove the highest bit whenever at least k numbers are the same in it

[Open the question](../../../Questions/2301C-Learning-Bitwise-Operations.md)

## Each allowed bit can be used at most n times
**Idea:** if `a&m==a` then a can only use the bits of m, once each. With n numbers each bit of m can be used 0 to n times. Fill from the highest bit, taking as many as possible.

### Test Generator
- s must be the sum of n submasks of m, so it is a sum of the bits of m, each used at most n times
- for a fixed n take `min(n,sum/bit)` from the highest bit, and see if 0 is left
- more numbers never hurt, so binary search n

[Open the question](../../../Questions/2203C-Test-Generator.md)

## Use 0 and all bits on to tell AND, OR, XOR apart
**Idea:** `0&c=0` but `0|c` and `0^c` are c. And with all bits on, `q|c=q` but `q^c` is c flipped. So two inputs are enough to know the operation.

### Seek the Truth
- put 0: if f(0)=0 it is AND
- else f(0)=c. Put q (all bits on): if q is in the set it is OR, else XOR
- special case c=q, there OR gives q and XOR gives 0 and both are already in the set. Use 1 instead.

[Open the question](../../../Questions/2222E-Seek-the-Truth.md)
