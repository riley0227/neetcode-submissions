class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seenDict = defaultdict(int)

        for i in range(len(nums)):
            compliment = target - nums[i]
            if compliment in seenDict:
                return [seenDict[compliment], i]
            seenDict[nums[i]] = i

        return [];