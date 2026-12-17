class Solution:
    def twoSum(self, n: List[int], t: int) -> List[int]:
        '''
        so i can think of a n^2 solution, is there a better way?

        brute force?
            1,2 - 1,3 - 1,4...
            2,3 - 2,4 - 2,5...

        another way is to get de sum of t:
            3: 3+0, 1+2, 2+1

        n is sorted in ascending order

        ok so there's a o(n) solution:
            i put together a hashmap of n w/ value as key, and index as val
            for [1,2,3,4] it's {1:0, 2:1...}
            then go num through n:
                get t - num: remainder
                if remainder in cache and cache[rem] > cache[num]:
                    return [cache[num] + 1, cache[rem] + 1]

        6
        [1,2,3,3,4]
        '''
        # put together cache
        cache = {}
        for i in range(len(n)):
            if n[i] in cache:
                cache[n[i]].append(i)
            else:
                cache[n[i]] = [i]

        # print(f'cache: {cache}')
        for i in range(len(n)):
            num = n[i]
            rem = t - num

            if rem in cache:
                # cSum = sum(1 for val in cache[rem] if val > i)
                cSum = next((x for x in cache[rem] if x > i), None)
                print(f'cSum: {cSum}')
                
                if cSum:
                    return [i + 1, cSum + 1]