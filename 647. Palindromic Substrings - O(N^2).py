class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        
        def expand(l: int, r: int) -> int:
            count = 0
            while l >= 0 and r < len(s):
                
                #invalid -> stop
                if s[l] != s[r]:
                    break
                
                #valid -> expand search
                count += 1
                l -= 1
                r += 1
            return count

        
        for center in range(len(s)):
            #odd palindome -> pick center and expand left+right
            res += expand(center,center)
            #even palindome (edge case)
            res += expand(center,center+1)
        
        return res
