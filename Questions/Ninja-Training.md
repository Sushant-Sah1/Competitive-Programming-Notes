# Ninja Training
[GeeksForGeeks](https://www.geeksforgeeks.org/problems/geeks-training/1) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** also store what was done on the last day, because the next day depends on it.

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#store-what-was-done-last): Store what was done last
<!-- used:end -->

## Statement
Each day the ninja does one of 3 trainings, each one gives some points. The same training can't be done on two days in a row. Find the max points.

## Full logic
1. If we only keep "best till day i", we don't know which training was done on day i. Then we can't decide day i+1.
2. So add it to the state: dp[i][j] = max points till day i where training j is done on day i.
3. `dp[i][j]=points[i][j]+max(dp[i-1][k])` for every k!=j.
4. Every point is positive, so there is never a reason to start again. We always add to the previous one.
5. Only the previous day is needed, so 3 variables pa, pb, pc are enough.

**Example:** day 1 = 10 40 70, day 2 = 20 50 80, day 3 = 30 60 90. dp day 2 = 90, 120, 120. Day 3 = 150, 180, 210. Answer 210 (70+50+90).

<details><summary><b>Code</b></summary>

```cpp
int ninjaTraining(int n, vector<vector<int>> &points)
{
    int pa=points[0][0];
    int pb=points[0][1];
    int pc=points[0][2];
    for(int i=1;i<n;i++){
        int a=points[i][0]+max(pb,pc);
        int b=points[i][1]+max(pa,pc);
        int c=points[i][2]+max(pa,pb);
        pa=a;
        pb=b;
        pc=c;
    }
    return max(pa,max(pb,pc));
}
```
</details>
