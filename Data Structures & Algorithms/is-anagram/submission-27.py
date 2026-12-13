class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dictT = defaultdict(int)
        dictS = defaultdict(int)

        for i in range(len(s)):
            dictT[ord(t[i]) - ord('a')] += 1
            dictS[ord(s[i]) - ord('a')] += 1

        if dictT == dictS:
            return True

        return False

        
