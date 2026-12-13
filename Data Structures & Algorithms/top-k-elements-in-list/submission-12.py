class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countNum = defaultdict(int)
        for n in nums:
            countNum[n] += 1
        
        pairs = []
        for num, cnt in countNum.items():
            pairs.append([cnt, num])
        pairs.sort()
        
        result = []
        count = 0
        while count < k:
            result.append(pairs.pop()[1])
            count += 1

        return result
             

        


