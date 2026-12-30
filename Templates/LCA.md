# Lowest Common Ancestor

LCA depends on the root. It is the first node with both the required nodes in its subtree:
- both are in 2 different children, or
- one of them is the LCA itself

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
