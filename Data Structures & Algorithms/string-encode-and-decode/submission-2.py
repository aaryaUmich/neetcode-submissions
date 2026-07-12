class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            res+=string+"}"
        return res
    
    
    def decode(self, s: str) -> List[str]:
        res = []
        string = ""
        for char in s:
            if char!="}":
                string+=char
            else:
                res.append(string)
                string = ""
        return res
        
