# Partition Problems: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Find the allowed cut places](#find-the-allowed-cut-places): Reverse Partition
- [The whole array tells the value](#the-whole-array-tells-the-value): Median Partition, Nimish and Partitioning
- [Join the parts](#join-the-parts): Nimish and Partitioning
- [Finish each part as early as possible](#finish-each-part-as-early-as-possible): Predominant Frequency Division
<!-- ideas:end -->

## Find the allowed cut places
**Idea:** the condition on every part becomes a condition on each cut. Then count or choose from the allowed places.

### Reverse Partition
- a cut is possible only where both prefix sums are equal

[Open the question](../../../Questions/2285D-Reverse-Partition.md)

## The whole array tells the value
**Idea:** all parts have the same median or XOR, so it can be found from the whole array before cutting.

### Median Partition
- the median of every part is the median of the whole array
- then dp over the last part, checking it with prefix counts

[Open the question](../../../Questions/2222C-Median-Partition.md)

### Nimish and Partitioning
- whole XOR 0 means 2 parts work, otherwise every part has XOR = whole XOR

[Open the question](../../../Questions/696453J-Nimish-and-Partitioning.md)

## Join the parts
**Idea:** many parts can be joined and stay valid, so only the smallest number of parts has to be checked.

### Nimish and Partitioning
- 3 parts with the same XOR become 1, so only 2 or 3 parts have to be checked

[Open the question](../../../Questions/696453J-Nimish-and-Partitioning.md)

## Finish each part as early as possible
**Idea:** if the later parts have an easier condition, the shortest valid part now is the best.

### Predominant Frequency Division
- the shortest first part, then the shortest second part, and the rest can be anything

[Open the question](../../../Questions/2242B-Predominant-Frequency-Division.md)
