class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        '''
        hmm i can remember de algo but that's not really the point is it?

        do i understand the algo? i do barely. So i need to understand it well first then move on to the next step.

        whats the next step? being able to implement the pattern when there are slight changes to the problem. Then being able to come up w/ it on my own. The last step may be a little ambitious lol.

        ok so let's explain the problem using plain language:
        i'm going to look back 2 spots always. i'm using 2 pointers, curr and right. if curr is diff from 2 spots back then overR then curr += 1. repeat. 
        how do i handle de initialization? doing (curr < 2) so you increment curr and you overR curr w/ itself so doing nothing. you continue on doing nothing if nums is legit. 
        so the main deal is if it's a duplicate then you stay there by skipping de inc and overwrite.
        and you can return curr because it's 0 indexed array positioning, so returning index position 5 means there were 5 legitimate values in nums.
        '''
        curr = 0

        for num in nums:
            if curr < 2 or num != nums[curr-2]:
                nums[curr] = num
                curr += 1

        return curr

