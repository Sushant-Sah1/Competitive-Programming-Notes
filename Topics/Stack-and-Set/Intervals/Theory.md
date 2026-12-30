# Intervals

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Segments [l,r]. Questions are about which ones touch each other.

[l1,r1] and [l2,r2] touch if `l2<=r1` and `l1<=r2`.

## Sort by the beginning
After sorting by l, every earlier segment already satisfies "starts before". So only the end has to be checked.

- **earlier ones which still touch:** end >= the current l. Keep the ends in a min priority queue, and pop the ones which are finished. The next segments start even later, so the popped ones are never needed again.
- **later ones which touch:** beginning <= the current r. The beginnings are sorted, so upper_bound.

![segments of the use case](../../../images/intervals.png)

**Use case:** [1,2] [2,3] [3,5] [4,5]

| segment | queue after popping (ends) | start inside | touches |
|---|---|---|---|
| [1,2] | empty | [2,3] | 1 |
| [2,3] | 2 | [3,5] | 2 |
| [3,5] | 3 | [4,5] | 2 |
| [4,5] | 5 | none | 1 |

## Ideas and their questions
<!-- ideas:start -->
- [Sort by beginning, drop the finished ones](Questions.md#sort-by-beginning-drop-the-finished-ones): Sahasransh and Good Sets
<!-- ideas:end -->
