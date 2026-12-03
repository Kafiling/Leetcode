from _heapq import heappush
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # fixed 1 number first
        # it turned into 2 sum problem with first number as traget
        # to slove two sum : -> set
        res = set()
        #fixed first number
        for i in range(len(nums)):
            seen = set()
            for j in range(i+1,len(nums)):
                need = nums[i] + nums[j]
                if -1 * need in seen:
                    res.add(tuple(sorted([nums[i],nums[j],-1*need])))
                seen.add(nums[j])
        
        return [list(t) for t in res]
                