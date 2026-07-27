class Solution:
    def longestCommonPrefix(self, s: List[str]) -> str:

        mini = 1e9
        n  = len(s)
        for i in s:
            if len(i)<mini:
                mini = len(i)
        j = 0
        first = s[0]
        ans = ""
        print(mini)
        while j<mini:
            for i in range(1,n):
            
                if first[j]!=s[i][j]:
                    return ans

            ans+=first[j]
            j+=1
        return ans



        