# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        '''
        ok so we can insert in logn time

        let's review bst

        from node, go left or right depending on val vs. node.val
            if there's no node.left or node.right for the direction you want to go
            create a new node and insert the node into the null place
            return root
        '''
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
        