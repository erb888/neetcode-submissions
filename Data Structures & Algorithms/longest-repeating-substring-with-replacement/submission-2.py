class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        res = 0
        maxF = 0
        cache = {}
        lent = len(s)

        # initialize loop
        for R in range(lent):
            # start from 0 and expand out
            # at each point add to count (cache[s[R]] += 1)
            if s[R] in cache:
                cache[s[R]] += 1
            else:
                cache[s[R]] = 1

            if cache[s[R]] > maxF:
                maxF = cache[s[R]]
            # make sure that it's valid (R - L + 1) - maxF <= k:
            if (R - L + 1) - maxF <= k:
                res = (R - L + 1) if (R - L + 1) > res else res
            else:
                # and continue incrementing till it's valid
                while (R - L + 1) - maxF > k:
                    cache[s[L]] -= 1
                    L += 1

        return res