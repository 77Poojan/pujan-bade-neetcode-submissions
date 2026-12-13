class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result, sol = [], []

        def backtrack(i, summ):
            if summ == target:
                result.append(sol[:])
                return 

            for j in range(i, len(nums)):
                if summ + nums[j] > target:
                    continue
                sol.append(nums[j])
                backtrack(j, nums[j] + summ)
                sol.pop()

        backtrack(0, 0)
        return result