class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        #2D DP solution
        #set up dp matrix -> overflow row + col is 0
        dp = [[-1 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]
        
        #top down -> recursive
        def helperLCS(i:int,j:int) -> int:
           
            if i > len(text1)-1  or j > len(text2)-1:
                return 0
                
            #if already compute -> retrive from DP
            if dp[i][j] != -1:
                return dp[i][j]

            value = 0
            #if letter match -> move right+down
            if text1[i] == text2[j]:
                value = 1 + helperLCS(i+1,j+1)
                dp[i][j] = value
                return value

            #if not match -> max(right,down)
            value = max(helperLCS(i+1,j),helperLCS(i,j+1))
            dp[i][j] = value
            return value
        
        res = helperLCS(0,0)
        return res
