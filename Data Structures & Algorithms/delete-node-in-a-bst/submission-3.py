# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def addNode(self, root: Optional[TreeNode], node: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return node

        if node.val > root.val:
            root.right = self.addNode(root.right, node)
        else:
            root.left = self.addNode(root.left, node)

        return root

    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        '''
        now it's deletion

        the search part i have it down
        the deletion part needs to be worked out

        what does it mean to delete a node?
        essentially repoint the pointers
        that's the tricky part if node has children

        if no children just return
        if 1 child then just repoint that 1 child
        if 2 children then repoint the left and pointers

        if not root:
            return root

        if key > root.val:
            root.right = del(root.right, key)
        elif key < root.val:
            root.left = del(root.left, key)

        do stuff now
        if root.left and root.right:
            root.left.right = root.right
            return root.left
        if root.left:
            return root.left?
        if root.right:
            return root.right?

        return None
        '''
        if not root:
            return root

        if key > root.val:
            root.right = self.deleteNode(root.right, key)
            return root
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
            return root

        # do stuff now
        if root.left and root.right:
            if root.left.right:
                temp = root.left.right
                root.left.right = root.right
                self.addNode(root.left.right, temp)
            else:
                root.left.right = root.right

            return root.left

        if root.left:
            return root.left
            
        if root.right:
            return root.right

        return None