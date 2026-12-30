# XOR: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Same numbers cancel](#same-numbers-cancel): Unique Numbers (1 and 2)
- [Join parts which have the same XOR](#join-parts-which-have-the-same-xor): Nimish and Partitioning
- [Work on the prefix XOR, not on the array](#work-on-the-prefix-xor-not-on-the-array): XOR Problem
<!-- ideas:end -->

## Same numbers cancel
**Idea:** `x^x=0`. So XOR of everything removes all the numbers which come even times.

### Unique Numbers (1 and 2)
- one unique number: XOR of all is the answer
- two unique numbers: XOR of all is a^b. Take any bit which is on in it, a and b differ there. Split the array by that bit and XOR both groups.

[Open the question](../../../Questions/Unique-Numbers.md)

## Join parts which have the same XOR
**Idea:** `x^x^x=x`. 3 parts with XOR x can be joined into 1 part which still has XOR x. So instead of many small parts, look for a few big ones.

### Nimish and Partitioning
- all the components must have the same XOR
- even number of parts: total XOR is 0, and then any single cut works
- odd number of parts: keep joining 3 into 1, till only 3 parts are left. So 2 cuts are enough

[Open the question](../../../Questions/696453J-Nimish-and-Partitioning.md)

## Work on the prefix XOR, not on the array
**Idea:** a subarray has XOR 0 when two prefix XORs are equal. So make the prefix XOR array first, and get the elements from it: `a[i]=pref[i]^pref[i-1]`.

### XOR Problem
- a new prefix value adds no XOR 0 subarray, a value which comes the 2nd time adds one, the 3rd time adds two
- best is every possible value exactly twice
- then only order them such that neighbours have XOR<=n

[Open the question](../../../Questions/2271C-XOR-Problem.md)
