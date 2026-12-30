# DSU (Disjoint Set): Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [One choice decides the full group](#one-choice-decides-the-full-group): The Infero Selection Mystery
- [Skip the edges which connect nothing new](#skip-the-edges-which-connect-nothing-new): Spellbinding Strings
<!-- ideas:end -->

## One choice decides the full group
**Idea:** if choosing here forces the choice there, join them. Then count the ways for each group and multiply.

### The Infero Selection Mystery
- join a[i] and b[i]. Each group has 2 ways, or 1 if something in it is known

[Open the question](../../../Questions/696453E-Infero-Mystery.md)

## Skip the edges which connect nothing new
**Idea:** before joining, check if both are already in one group. If yes, this edge only makes a cycle.

### Spellbinding Strings
- a spell between two connected letters is not needed

[Open the question](../../../Questions/694932G-Spellbinding-Strings.md)
