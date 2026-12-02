class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
        Hmm so this is an interesting problem here

        i've come across it before but i've forgotten completely how to do it which is good

        what do i know here?
            sliding window morph
            time is O(n)?? need to check
            i know longest substr w/o repeating chars
                
            i need to find the longest substr w/ repeating chars 
                and now add de wrinkle of replacement

                what does this mean? i can replace any char up to k times in a window to get max size

        implement algo for finding the longest repeating substrings
            and then add de wrinkle of ignoring diffs up to k times

        boundaries:
            inclusive so R - L + 1, strikes <= k

        vars:
            L = 0
            lent = len(s)
            strikes = 0
            res = 0
            currVal = s[0]
            currRes = 0

        logic:
            initialize loop
            for R in range(lent):
                start from 0 and expand out
                at each point add to count (cache[s[R]] += 1)
                make sure that it's valid (R - L + 1) - maxF <= k:
                    if so:
                        res = (R - L + 1) if (R - L + 1) > res else res
                        then continue

                    else:
                        cache[s[L]] -= 1
                        L += 1
                        and continue incrementing till it's valid

            return res
        '''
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