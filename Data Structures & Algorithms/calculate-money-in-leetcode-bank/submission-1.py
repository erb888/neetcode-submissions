class Solution:
    def totalMoney(self, n: int) -> int:
        '''
        hmm interesting problem

        so increment by 1
        then on de 7th day after that increase de increment amount by 1

        so the simplest is to have an incrementer loop instead of doing
        a division by 7 so you avoid dealing w/ remainders

        boundaries:
            inclusive since n is number and not an array
            also i use range starting off at 1

        vars:
            incrementer = 0
            currVal = 1
            week = 0
            res = 0

            1 2 3 4 5 6 7 8 9 10 11 12 13 14 15

        logic:
            for i in range(n, 1, 1):
                week += 1

                if week > 7:
                    week = 1
                    currVal += 1
                    incrementer = currVal - 1
                
                incrementer += 1
                res += incrementer

            return res
        '''
        incrementer = 0
        currVal = 1
        week = 0
        res = 0

        for i in range(n):
            week += 1

            if week > 7:
                week = 1
                currVal += 1
                incrementer = currVal - 1
            
            incrementer += 1
            res += incrementer

        return res
