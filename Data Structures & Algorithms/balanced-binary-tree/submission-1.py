# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        '''
        hmm good problem

        so how do i solve this problem?

        what is the smallest problem i can solve?

        i know this is dfs

        so i can do inorder traversal to get to the smallest subtree
        and return the height there
        then check whether it's balanced
        '''
        isBalance = True

        def travel(node):
            nonlocal isBalance

            if not isBalance or not node:
                return 0

            lHite = travel(node.left)
            rHite = travel(node.right)

            dif = abs(lHite - rHite)

            if dif > 1:
                isBalance = False

            return 1 + max(lHite, rHite)

        travel(root)
        return isBalance