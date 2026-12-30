# OR: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [OR has a limit of 2n](#or-has-a-limit-of-2n): Cobb
- [OR never makes a number smaller](#or-never-makes-a-number-smaller): Strange Test
- [Prefix OR only grows, so find where it wins](#prefix-or-only-grows-so-find-where-it-wins): Drama
<!-- ideas:end -->

## OR has a limit of 2n
**Idea:** if a,b<=n then `a|b<=2*n`. So the OR part of an expression can only change the answer by a fixed amount, and anything worse than that can be skipped.

### Cobb
- maximise `i*j-k*(a[i]|a[j])`
- the second part is between 0 and 2*n*k
- so if i*j is less than the best pair n*(n-1) by more than 2*n*k, it can never win. Only the last 2k or so places are left.

[Open the question](../../../Questions/1554B-Cobb.md)

## OR never makes a number smaller
**Idea:** `a|b>=a` and `a|b>=b`. So after doing `a=a|b`, a is already at least b, and some of the other operations become useless.

### Strange Test
- operations are a++, b++, a=a|b, and we want a=b
- after the OR a>=b, so only b++ is useful. So OR is used at most once
- this makes it one expression that can be minimized

[Open the question](../../../Questions/1632C-Strange-Test.md)

## Prefix OR only grows, so find where it wins
**Idea:** the prefix OR only grows and the OR of the rest only shrinks. So once the prefix is bigger it stays bigger, and only the first such place matters. It wins at some highest bit j, which the prefix has and the rest does not.

### Drama
- fix the bit j where the prefix wins
- all the elements having bit j must go in the prefix, otherwise the rest also has it
- the prefix must also have every higher bit of the total OR
- answer is n - (size of the smallest such prefix)

[Open the question](../../../Questions/2294D-Drama.md)
