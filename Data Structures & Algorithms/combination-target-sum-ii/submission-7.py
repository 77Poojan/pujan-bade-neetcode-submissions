class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result, sol = [], []

        def backtrack(i, summ):
            if summ == target:
                result.append(sol[:])
                return 

            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j - 1]:
                    continue
                if candidates[j] + summ > target:
                    continue
                sol.append(candidates[j])
                backtrack(j + 1, candidates[j] + summ)
                sol.pop()

        backtrack(0, 0)
        return result