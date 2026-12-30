# To do

Questions still to be written up. When one is done, delete its row here.

- (E) = no idea was written down, so it comes from the code plus the tutorial.
- "-" = nothing written about what went wrong. Check the failed submissions.
- "Also linked from" = the topic pages it should appear on.

## DP

| Problem | Key idea | What went wrong | Also linked from |
|---|---|---|---|
| 1796D Maximum Subarray | Extend or restart, j elements boosted | - | Subarrays |
| 2167G Smooth Array | Keep the costliest non-decreasing subsequence (E) | - | LIS |
| 2000F Color Rows and Columns | Cost of p points per rectangle, then knapsack | Misread "at least k" | Why DP |
| 2194E Turtle Strikes Back | Best path through a cell vs around it | - | Grid |
| 1992F Valuable Cards | Store only divisors of x | Misread the question first | Previous info, Pruning |
| 2249A Rank Subsequence | Fix the final length first (E) | - | Greedy |
| 2025D Attribute Checks | Best score per intel value | - | Difference array |
| 2086D Even String | Split letters into odd/even places | - | Combinatorics, Knapsack |
| 2143D1 Inversion Graph | Largest, and largest with a bigger one before it | - | LIS |
| 2029C New Rating | Three phases: before, skipped, after | Greedy failed | Why DP |
| 2165B Marble Council | Chosen counts add up to at least the max (E) | - | Combinatorics |
| 2022C Gerrymandering | 3 border shapes (E) | - | Grid |
| 2078D Scammy Game Ad | Yours is O(n^2); compare with editorial | Several attempts left commented out | Overcomplicated list |
| 2222C Median Partition | Each part's median = whole array's median | Used a wrong observation first | Partition |
| 2195F Parabola | Sort, then longest chain through each | Sorted by vertex only, forgot the sign of a | **Precision**, LIS |
| 1875D Jellyfish and Mex | DP on the current MEX | - | - |
| 1324E Sleeping Schedule | dp[i][times slept early] | - | - |
| 696453 G Abhinav's Lost Array | Only remainder mod 3 matters | Tried counting triples/pairs with loops | Combinatorics, Why DP |
| Gym 106084 D | Palindrome with edits, two centres | Took only one centre from dp | Strings |

## Trees and Graphs

| Problem | Key idea | What went wrong | Also linked from |
|---|---|---|---|
| 1324F Max White Subtree | Rerooting | - | Templates |
| 2184F Cherry Tree | Knapsack mod 3 over children | Leaf check needs par != -1 | Knapsack |
| 2154D Catshock | Parity of distance, break leaves first | - | Constructive, Invariants |
| 2112D Reachability and Tree | Alternate directions, one node of degree 2 | Moved arrows around; first fix was only a special case | Constructive, Simpler state first |
| 2127D Root Built by Love | At most 2 non-leaf neighbours | - | Combinatorics |
| 2112E Tree Colorings | Children multiply as ways+2 | - | DP, Maths (divisors) |
| 2117F Wildflower | At most 2 leaves, compare branch lengths | - | Combinatorics |
| 106179 E Counting Is Fun | Exactly x = at least x - at least x+1 | Choosing from leaves counts twice | Combinatorics |
| 663466 C Norse, E Gain Walk | Subtree size = ones; one-way vs return trip | - | Expression |
| 106185 E | One DFS, sort once at the end | Sorted after every return | - |
| 2196C2 Interactive Graph | Skip ahead by number of paths | - | Interactive |
| 696453 E Infero Mystery | Forced choices make cycles, 2 ways each | - | DSU, Permutations |
| 694932 G Spellbinding | Redundant pair = cycle, so MST | - | - |
| 106084 E | Dijkstra with max instead of sum | Gave up in contest | Templates |

## Greedy, Constructive, Binary Search

| Problem | Key idea | What went wrong | Also linked from |
|---|---|---|---|
| 1919C Grouping Increases | Only the two last elements matter | - | Proof tricks |
| 2001D Max Min Subsequence | Never go past an element's last chance | - | Subsequences |
| 2237C Duck Surplus | Test another order on A>B>C | Couldn't prove it, lost time | Proof tricks |
| 2038L Bridge Renovation | List useful ways to cut a plank | - | - |
| 2018A Cards Partition | Try deck size from n down | - | Partition |
| 2233C Cost of Bracket Sequence | Leftovers look like `))) (((` | Deleting one bracket may change nothing | Stack, Strings |
| 2171E Anisphia | `_ x x _ x x` | Threw away a correct idea | Maths |
| 2233B Different Distances | Blocks of 2 and 3 | - | Small parts |
| 2122C Manhattan Pairs | Split by rank, not value | Took the farthest pair each time | - |
| 696453 I Dominos | Join into 2x2 blocks | - | - |
| 1996F Bomb | Search the last value taken | Ties at the border | Greedy |
| 2203C Test Generator | Search answer, check from high bit | - | Bits |
| 2275D Precision Alignment | Search the final sum (E) | 6 WAs before AC; the reason comes from comparing the attempts | **Precision** (your choice: fractions as pairs). The accepted code has no fractions, so check the statement and the 6 WAs for where it fits |
| 2110D Fewer Batteries | Fix the limit, then DP | - | DP on graphs |
| 106084 J Gas Station | Search d, place stations in a DFS | First idea left the shortest path | Trees |

## Subarrays, Stack, Bits, Maths, Combinatorics, Games

| Problem | Key idea | What went wrong | Also linked from |
|---|---|---|---|
| 2289D Yuzhnouralsk | Prefix sums, then inversions (E) | - | Change of Representation, Sorting |
| 2184E Exquisite Array | Count by smallest difference | - | DSU |
| 2137F Prefix Max Invariance | (E) | - | - |
| 696453 DI Matching Pairs | Count windows for each pair | - | Expectation |
| 2205D Simons and Peaks | Fix the final valley | Thinking "between peaks" was harder | Start from the end |
| 2035D Real Number Problem | Push powers of 2 right | - | **Precision** |
| 2036F XORificator | XOR of 0..n repeats every 4 | - | - |
| 2222E Seek the Truth | (E) | Missed what happens with all bits on | Interactive |
| 2294D Drama | (E) | - | DP over masks |
| 2271C XOR Problem | Build prefix XORs (E) | - | Change of Representation |
| 696453 J Nimish Partitioning | 2 or 3 parts are enough | Counted bits first | Partition, Trees |
| 1554B Cobb, 2164B Even Modulo | Only a few values matter | - | Pruning |
| 2043D Problem about GCD | Stop when it can't improve | TLE without the early stop | Pruning |
| 2144D Price Tags | Loop over multiples | Map was too slow | Pruning |
| 2171G Sakura Adachi | Small mod kills big factorials | - | Bits |
| 2246C 0mar | (E) | - | Subsequences |
| 1717D Madoka | Count by number of flips | - | - |
| Product Positive | Win in one move | - | - |

**LeetCode-style, about 40:** 7 DP pages (1D, Knapsack, LIS, LCS, Matching, Grid, Stocks) plus the Trees and Stack pages. Each problem: state, transition, base case, what changed from the previous problem, code folded. Broken images come back from the DSA folder on the laptop.

**Your solved problems with real "what went wrong" text but no note yet:** Trulimero Trulicina (2094F), Rounds 1104 B, C, D, Round 1102 B, Round 1103 D. I suggest adding them, since these lessons are rare.

A "-" in the tables above only means nothing is *written*. Where you had failed attempts, I fill it in from your submissions.

**Also solved, no note yet:** 2244C, 2242B, 2242C, 2244E, 2246D, 2230D. They get full notes.
