class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append("#")
            res.append(s)
        return "".join(res)



    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        j = 0
        while i < len(s):
            strLength = 0
            while s[i] != "#":
                i += 1
            strLength = int(s[j:i])
            j = i + 1
            i = i + strLength + 1
            result.append(s[j:i])
            j = i
        
        return result
            



            

            



