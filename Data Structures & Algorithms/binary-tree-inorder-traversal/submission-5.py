# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        '''
        ok so inorder means left to right

        if not root:
            return root

        inorderTraversal(root.left)
        print(root.val)
        inorderTraversal(root.right)
        '''
        res = []

        def inorder(root):
            if not root:
                return root

            inorder(root.left)
            res.append(root.val)
            inorder(root.right)

        inorder(root)
        return res