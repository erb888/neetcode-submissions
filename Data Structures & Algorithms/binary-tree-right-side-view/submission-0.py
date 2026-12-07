# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        '''
        so return only the right most node of each level
        so that means bfs solution

        go through each level, and add de val of de last node

        boundaries:
            exclusive i < len(que)

        vars:
            res = []
            que = deque()

        logic:
            initialize
            if root:
                que.append(root)

            loop through tree
            while que:
                lent = len(que)

                loop through level
                for i in range(lent):
                    node = que.popleft()

                    if i == (lent - 1):
                        res.append(node.val)

                    if node.left:
                        que.append(node.left)
                    if node.right:
                        que.append(node.right)

            return res
        '''
        res = []
        que = deque()

        # initialize
        if root:
            que.append(root)

        # loop through tree
        while que:
            lent = len(que)

            # loop through level
            for i in range(lent):
                node = que.popleft()

                if i == (lent - 1):
                    res.append(node.val)

                if node.left:
                    que.append(node.left)
                if node.right:
                    que.append(node.right)

        return res