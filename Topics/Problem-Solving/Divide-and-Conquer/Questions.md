# Divide and Conquer: Questions

[Theory](Theory.md) | [Home](../../../README.md)

## Split by the highest bit, then ask the same question again
**Idea:** the highest bit matters more than all the lower ones together. So divide the elements into has and not has for this bit, and solve each group for the next bit. Each element is in one group only, so TC is n*(number of bits).

### Learning Bitwise Operations
- a group with less than k elements can't be used
- both groups can be used: solve both separately and take the min
- none can be used: this bit is in the answer for sure, so add it and go on with all the elements together

[Open the question](../../../Questions/2301C-Learning-Bitwise-Operations.md)


<!-- ideas:start -->
- [Split by the highest bit, then ask the same question again](#split-by-the-highest-bit-then-ask-the-same-question-again): Learning Bitwise Operations
<!-- ideas:end -->
