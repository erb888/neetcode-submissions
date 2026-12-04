# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.res = []

    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        '''
        ok so inorder means left to right

        if not root:
            return root

        inorderTraversal(root.left)
        print(root.val)
        inorderTraversal(root.right)
        '''
        if not root:
            return self.res

        self.inorderTraversal(root.left)
        self.res.append(root.val)
        self.inorderTraversal(root.right)

        return self.res