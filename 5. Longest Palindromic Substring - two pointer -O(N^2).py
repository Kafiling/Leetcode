class Solution:
    def longestPalindrome(self, s: str) -> str:
        longestLen = 1
        res = s[0]
        #odd palindome - > pick center then move l,r
        for i in range(len(s)):
            l,r = i-1,i+1
            while l >= 0 and r <= len(s) - 1:
                # invalid palindome
                if s[l] != s[r]: 
                    break
                
                #valid -> continue to expand
                if r-l+1 > longestLen:
                    longestLen = r-l+1
                    res = s[l:r+1]
                r += 1
                l -= 1
        #even palindome -> edge case

        for i in range(len(s)):
            l,r = i,i+1
            while l >= 0 and r <= len(s) - 1:
                # invalid palindome
                if s[l] != s[r]: 
                    break
                
                #valid -> continue to expand
                if r-l+1 > longestLen:
                    longestLen = r-l+1
                    res = s[l:r+1]
                r += 1
                l -= 1
        
        return res


