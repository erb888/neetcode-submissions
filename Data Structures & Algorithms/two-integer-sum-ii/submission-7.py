class Solution:
    def twoSum(self, n: List[int], t: int) -> List[int]:
        '''
        alright 2 pointers solution

        [1,1,2,3] 
        t = 2
        '''
        l = 0
        r = len(n) - 1

        while l < r:
            s = n[l] + n[r]

            if s > t:
                r -= 1
            elif s < t:
                l += 1
            else:
                return [l+1, r+1]