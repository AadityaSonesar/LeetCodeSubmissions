class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        minimum=len(strs[0])
        for i in strs:
            minimum=min(minimum, len(i))
        string=""
        for i in range(minimum):
            char=strs[0][i]
            for j in strs:
                if j[i]!=char:
                    return string
            string+=char
        return string