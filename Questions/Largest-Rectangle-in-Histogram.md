# Largest Rectangle in Histogram
[LeetCode 84](https://leetcode.com/problems/largest-rectangle-in-histogram/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** fix a bar as the height. It can spread till the first smaller bar on both sides, and a stack gives both at once.

<!-- used:start -->
**Used in**
- [Stack and Set / Stack](../Topics/Stack-and-Set/Stack/Questions.md#nearest-smaller-on-both-sides): Nearest smaller on both sides
<!-- used:end -->

## Statement
Heights of bars with width 1. Find the area of the largest rectangle inside them.

n<=1e5

## Full logic
1. The largest rectangle has the full height of some bar. So for each bar x find how far it can go: till the nearest **smaller** bar on the left and on the right.
2. Keep a stack of indices with increasing heights.
3. When a new bar i is smaller than the top x:
    - right limit of x is i
    - left limit of x is the one below it in the stack, as all the bigger ones between them were popped
    - area = v[x]*(i-left-1)

    ![the best rectangle](../images/histogram-1.png)

4. Pop and repeat till the top is not bigger. Then push i.
5. -1 is at the bottom, so that the left limit always exists.
6. At the end, the ones left in the stack can go till the end of the array: area = v[x]*(n-1-left).
7. Every bar is pushed and popped once. TC = O(n).

**Example:** 2 1 5 6 2 3. At the second 2: pop 6 (area 6), pop 5 (left limit is 1, width 2, area 10). Answer 10.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int largestRectangleArea(vector<int>& v) {
        stack<int>st;
        int ans=0,n=v.size();
        st.push(-1);
        for(int i=0;i<n;i++){
            while(st.top()!=-1){
                if(v[st.top()]>v[i]){
                    int x=st.top();
                    st.pop();
                    ans=max(ans,v[x]*(i-st.top()-1));
                }else{
                    break;
                }
            }
            st.push(i);
        }
        while(st.top()!=-1){
            int x=st.top();
            st.pop();
            ans=max(ans,v[x]*(n-1-st.top()));
        }
        return ans;
    }
};
```
</details>
