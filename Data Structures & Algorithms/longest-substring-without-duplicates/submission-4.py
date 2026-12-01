class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lent = len(s)
        cache = {}
        res = 0
        L = 0

        for R in range(lent):
            # print(f'\nR: {R}')
            # print(f'L: {L}')
            # print(f'res: {res}')
            # print(f'cache: {cache}')
            if s[R] in cache and cache[s[R]] >= L:
                L = cache[s[R]] + 1
                
            cache[s[R]] = R

            if R - L + 1 > res:
                res = R - L + 1
                
        return res