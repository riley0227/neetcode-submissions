class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        allNums = set(nums)
        res = 0

        for n in nums:
            if n - 1 not in allNums:
                curr = n
                streak = 0
                while curr in allNums:
                    streak += 1
                    curr += 1
                res = max(streak, res)

        return res
            
            