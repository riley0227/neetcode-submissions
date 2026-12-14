class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append("#")
            res.append(s)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
            i = 0
            j = 0
            res = []
            while i < len(s):
                while s[i] != "#":
                    i += 1
                lenWord = int(s[j:i])
                j = i + 1
                i = i + lenWord + 1
                res.append(s[j:i])
                j = i
            
            return res



            

            



