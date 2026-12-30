# Frog Jump
[Code360](https://www.naukri.com/code360/problems/frog-jump_3621012) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** the last jump. The frog comes to i only from i-1 or i-2, so the best of i needs only the best of these two.

<!-- used:start -->
**Used in**
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#the-last-step-decides): The last step decides
<!-- used:end -->

## Statement
n stairs with heights. The frog is at the first stair and wants to reach the last. From i it can go to i+1 or i+2, and a jump costs the difference of the heights. Find the least total cost.

## Full logic
1. dp[i] = least cost to reach stair i.
2. The last jump is from i-1 or from i-2, there is no other way.
    - from i-1: `dp[i-1]+abs(h[i]-h[i-1])`
    - from i-2: `dp[i-2]+abs(h[i]-h[i-2])`
3. Take the min of both. dp[0]=0 and dp[1]=abs(h[1]-h[0]).
4. Only the last two values are used, so keep `prev` and `prevprev` and drop the array.

**Example:** heights 10 20 30 10. dp = 0, 10, 20, 20. For the last one: from stair 3 it is 20+20=40, from stair 2 it is 10+10=20. Answer 20.

The recursion, memo and table versions are explained with this same question in [DP Basics](../Topics/DP/Basics/Theory.md).

<details><summary><b>Code</b></summary>

```cpp
int frogJump(int n, vector<int> &heights)
{
    if(n==1){
        return 0;
    }
    int prevprev=0;
    int prev=abs(heights[1]-heights[0]);
    for(int i=2;i<n;i++){
        int x=min(abs(heights[i]-heights[i-1])+prev,abs(heights[i]-heights[i-2])+prevprev);
        prevprev=prev;
        prev=x;
    }
    return prev;
}
```
</details>
