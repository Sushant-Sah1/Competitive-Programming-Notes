# Matching Two Strings: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Count the ways](#count-the-ways): Distinct Subsequences
- [Insert, delete, replace](#insert-delete-replace): Edit Distance, Palindromic Distance
- [One symbol which matches many](#one-symbol-which-matches-many): Wildcard Matching
<!-- ideas:end -->

## Count the ways
**Idea:** use this character or leave it, and add both.

### Distinct Subsequences
- leaving s[j] is always possible, using it only if it matches

[Open the question](../../../Questions/Distinct-Subsequences.md)

## Insert, delete, replace
**Idea:** each operation is one neighbour in the table. Least steps = 1 + min of the three.

### Edit Distance
- the base question

[Open the question](../../../Questions/Edit-Distance.md)

### Palindromic Distance
- edit distance between the front part and the back part read from the end
- answer is the min over all centres, both a character and a gap

[Open the question](../../../Questions/Palindromic-Distance.md)

## One symbol which matches many
**Idea:** "match one more" = finish the character of s but stay on the symbol of p.

### Wildcard Matching
- `*` has 3 choices: nothing, one, or one more

[Open the question](../../../Questions/Wildcard-Matching.md)
