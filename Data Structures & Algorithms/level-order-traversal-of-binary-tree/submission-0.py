# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        '''
        alright we got a leve order traversal problem
        that means bfs
        returning something like: [[1],[2],[3]]

        boundaries:
            exclusive coz we're dealing w/ queues and arrs
            i < len(queu)

        vars:
            res = []
            que = dequeue()

        logic:
            if root then que.append(root)

            while queue:
                level = []

                taking de snapshot
                for i in range(len(que)):
                    node = que.popleft()
                    level.append(node.val)

                    if node.left:
                        queue.append(node.left)
                    if node.right:
                        queue.append(node.right)

                res.append(level)

            return res
        '''
        res = []
        que = deque()

        if root:
            que.append(root)

        while que:
            level = []

            # taking de snapshot
            for i in range(len(que)):
                node = que.popleft()
                level.append(node.val)

                if node.left:
                    que.append(node.left)
                if node.right:
                    que.append(node.right)

            res.append(level)

        return res