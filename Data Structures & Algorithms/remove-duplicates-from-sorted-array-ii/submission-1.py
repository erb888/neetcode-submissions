class Solution:
    def removeDuplicates(self, n: List[int]) -> int:
        '''
        hmm interesting so remove duplicates after the first 2 problem

        so the logic is to go through and use a leapfrog technique

        start at 0 and remove the duplicates after 1
        if you reach a different val,
        then bring the legs up and repeat

        boundary:
            exclusive i < n

        vars:
            L = 0
            sec = L + 1

        logic:
            for R in range(n):
                if R == L:
                    continue

                if n[R] == n[L] and R != sec:
                    n[R] = 'x'
                    continue

                if n[R] != n[L]:
                    L = R
                    sec = L + 1

            for i in range(n):
                if n[i] == 'x':
                    del n[i:i+1]

            return n
        '''
        L = 0
        sec = L + 1
        lent = len(n)

        for R in range(lent):
            t = len(n)

            if R >= t:
                break

            if R == L:
                continue

            while (R < t and n[R] == n[L] and R != sec):
                del n[R:R+1]
                t = len(n)

            if R < t and n[R] != n[L]:
                L = R
                sec = L + 1

        return len(n)