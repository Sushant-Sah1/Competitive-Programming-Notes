# Lowest Common Ancestor

[Home](../../../README.md)

## What is it
For two nodes p and q: the lowest node which has both of them in its subtree. It depends on the root.

## How to think
The LCA is the first node (from below) which sees both. There are 2 cases:
- p and q are in the subtrees of 2 different children
- one of them is the LCA itself, and the other is somewhere below it

So each node tells its parent "I have seen at least one of them". The first node where two of these are true (left, right, itself) is the answer.

## Template
```cpp
class Solution {
public:
    bool func(TreeNode* root, TreeNode* p, TreeNode* q,TreeNode*&ans){
        if(root==NULL){
            return false;
        }
        bool cur=false;
        if(root==p ||root==q){
            cur=true;
        }
        bool l=func(root->left,p,q,ans);
        bool r=func(root->right,p,q,ans);
        if((l&&r) || (l&&cur) || (r&&cur)){
            ans=root;
        }
        return (cur||l||r);
    }
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        TreeNode*ans=NULL;
        func(root,p,q,ans);
        return ans;
    }
};
```
**Use case:** 3 has children 5 and 1. 5 has children 6 and 2.
- p=6, q=2: at 5, left is true and right is true. LCA = 5.
- p=5, q=2: at 5, cur is true and right is true. LCA = 5 itself.
- p=6, q=1: at 5 only left is true. At 3 both sides are true. LCA = 3.

![three cases of LCA](../../../images/tree-lca.png)

One query costs O(n).
