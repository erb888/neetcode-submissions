class Solution:
    def minSubArrayLen(self, t: int, nums: List[int]) -> int:
        '''
        look for minimal length subarr

        if nothing then return 0

        inclusive sum >= t, also R - L + 1

        vars:
            L = 0
            currSum = 0
            res = int('inf')

        logic:
            expand out R
            currSum += nums[R]

            while currSum >= t:
                currLent = (R - L + 1)
                check if currLent < res:
                    if so then res = currLent

                currSum -= nums[L]
                L += 1

            return 0 if res == int('inf') else res
        '''
        L = 0
        currSum = 0
        res = float('inf')

        for R in range(len(nums)):
            currSum += nums[R]

            while currSum >= t:
                currLent = (R - L + 1)
                if currLent < res:
                    res = currLent

                currSum -= nums[L]
                L += 1

        return 0 if res == float('inf') else res
