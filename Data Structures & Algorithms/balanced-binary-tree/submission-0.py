# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(root):
            if not root:
                return [True, 0]
            
            right_subtree, left_subtree = dfs(root.right), dfs(root.left)
            balanced = right_subtree[0] and left_subtree[0] and abs(left_subtree[-1] - right_subtree[-1]) <= 1 

            return [balanced, 1+ max(right_subtree[-1], left_subtree[-1])]
        
        return dfs(root)[0]