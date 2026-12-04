class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #binary search -> monotonic function
        # F,F,T

        #sum all the banana we have/h -> minimun k that may be  not slove the problem (minimium bound)
        # maximum bound k = plie with most banana

        # find lower bound
        low = max(1,sum(piles) // h)

        # find higher bound
        high = max(piles)

        def helperValidateK(k:int) -> bool:
            hours = 0
            for pile in piles:
                hours += (pile + k - 1) // k   # ceil(pile / k) using integers only
            return hours <= h
            
        #perform binary search
        
        while low < high:
            middle = (low+high) // 2
            # True -> middle is too high
            if helperValidateK(middle):
                high = middle
            # Falus -> middle is too low
            else:
                low = middle +1
        
        return low
