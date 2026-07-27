class Solution:

    def encode(self, s: List[str]) -> str:
        ans = ""
        for i in s:
            ans+=i
            ans+="&1"
            
        return ans

    def decode(self, s: str) -> List[str]:
        l = list(s.split("&1"))
        l.pop()
        return l
