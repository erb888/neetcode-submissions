# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        def search(node, val):
            if not node:
                newNode = TreeNode(val)
                return newNode

            if val > node.val:
                if node.right:
                    search(node.right, val)
                else:
                    newNode = TreeNode(val)
                    node.right = newNode
            else:
                if node.left:
                    search(node.left, val)
                else:
                    newNode = TreeNode(val)
                    node.left = newNode

            return node

        return search(root, val)
        