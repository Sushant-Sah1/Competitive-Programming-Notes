# Longest Common Subsequence: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Compare the last characters](#compare-the-last-characters): Longest Common Subsequence (length and printing)
- [No gaps allowed](#no-gaps-allowed): Longest Common Substring
- [Palindrome = same as its reverse](#palindrome--same-as-its-reverse): Longest Palindromic Subsequence, Minimum Insertion Steps to Make a String Palindrome
- [The LCS stays, pay for the rest](#the-lcs-stays-pay-for-the-rest): Minimum Number of Deletions and Insertions, Shortest Common Supersequence, Minimum Insertion Steps to Make a String Palindrome
<!-- ideas:end -->

## Compare the last characters
**Idea:** match: take it and go back in both. No match: drop one of them and take the best.

### Longest Common Subsequence (length and printing)
- the base question, directly the template
- to print it, store the direction of each cell and walk back

[Open the question](../../../Questions/Longest-Common-Subsequence.md)

## No gaps allowed
**Idea:** for a substring, dp must mean "ends exactly here". On a mismatch it becomes 0, and the answer is the max over all cells.

### Longest Common Substring
- only the no match case is changed to 0

[Open the question](../../../Questions/Longest-Common-Substring.md)

## Palindrome = same as its reverse
**Idea:** put s against reverse(s), and a palindrome question becomes an LCS question.

### Longest Palindromic Subsequence
- LPS = LCS(s, reverse(s))

[Open the question](../../../Questions/Longest-Palindromic-Subsequence.md)

### Minimum Insertion Steps to Make a String Palindrome
- keep the LPS and give a partner to every other character, n-LPS

[Open the question](../../../Questions/Minimum-Insertions-Palindrome.md)

## The LCS stays, pay for the rest
**Idea:** what is common stays as it is. Every other character costs one operation or one extra place.

### Minimum Number of Deletions and Insertions
- delete n-LCS and insert m-LCS

[Open the question](../../../Questions/Minimum-Deletions-and-Insertions.md)

### Shortest Common Supersequence
- LCS is written once and the others are put around it, length n+m-LCS

[Open the question](../../../Questions/Shortest-Common-Supersequence.md)

### Minimum Insertion Steps to Make a String Palindrome
- the same with s and its reverse, then divided by 2

[Open the question](../../../Questions/Minimum-Insertions-Palindrome.md)
