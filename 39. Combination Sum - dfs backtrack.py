class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = []

        def dfs(start: int, path: list[int], remaining: int) -> None:
            # 1. base case: what do you do when remaining == 0?
            if remaining == 0:
                res.append(path)
                return 
            # 2. loop: which numbers can you try? (hint: what does `start` limit?)
            for i in range (start,len(candidates)):
            #    - when should you stop the loop early?
                if candidates[i] > remaining :
                    break
                newRemaining = remaining - candidates[i]
                newPath = path + [candidates[i]]
                dfs(i,newPath,newRemaining)
            # 3. choose -> recurse -> un-choose
          

        dfs(0, [], target)
        return res
