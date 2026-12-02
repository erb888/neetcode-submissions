class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        '''
        ok so this is sliding window morph problem

        what do i know? 
            i know de structure of swm
            the only thing is to figure out de constraint
            so what is de constraint?

        constraint:
            direction flips so if it goes one way
            last, then it needs to go the other way.
            Else start a new dirr w/ the last 2 nums.

        boundaries:
            inclusive (R - L + 1)

        test: [1,2,1]
        vars:
            L = 0
            res = 0
            currRes = 0
            dirr = None
            currDir = None

        logic:
            initialize loop
            for R in range(len(arr)):
                if R == 0:
                    last = 0
                else:
                    last = R - 1

                if arr[last] == arr[R]:
                    L = R
                    currRes = 1
                    
                    if currRes > res:
                        res = currRes

                    dirr = None
                    continue

                if arr[R] > arr[R - 1]:
                    currDir = 'up'
                else:
                    currDir = 'down'

                if dirr == None:
                    dirr = currDir

                if dirr == currDir:
                    L = R - 1
                    currRes = 2
                else:
                    currRes = R - L + 1
                    dirr = currDir

                if currRes > res:
                        res = currRes
        '''
        L = 0
        res = 0
        currRes = 0
        dirr = None
        currDir = None

        for R in range(len(arr)):
            if R == 0:
                last = 0
            else:
                last = R - 1

            if arr[last] == arr[R]:
                L = R
                currRes = 1
                
                if currRes > res:
                    res = currRes

                dirr = None
                continue

            if arr[R] > arr[R - 1]:
                currDir = 'up'
            else:
                currDir = 'down'

            if dirr == None:
                dirr = currDir

            if dirr == currDir:
                L = R - 1
                currRes = 2
            else:
                currRes = R - L + 1
                dirr = currDir

            if currRes > res:
                res = currRes

        return res