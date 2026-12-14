class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dictT = defaultdict(int)
        dictS = defaultdict(int)

        for i in range(len(s)):
            dictT[t[i]] += 1
            dictS[s[i]] += 1

        return dictT == dictS
