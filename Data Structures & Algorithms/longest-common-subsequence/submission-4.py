from functools import cache
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        @cache
        def LCS(i, j):
            if len(text1) == 0 or len(text2)==0:
                return 0
            if i<0 or j<0:
                return 0
            if text1[i] == text2[j]:
                return 1+(LCS(i-1, j-1))
            else:
                return max(LCS(i-1, j), LCS(i, j-1))
        return LCS(len(text1)-1, len(text2)-1)