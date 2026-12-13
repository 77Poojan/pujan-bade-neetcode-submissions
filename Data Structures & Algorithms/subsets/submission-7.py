class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []

        def backtrack(i, sol):
            result.append(sol[:])

            for j in range(i, len(nums)):
                if j > i and nums[j] == nums[j - 1]:
                    continue
                sol.append(nums[j])
                backtrack(j + 1, sol)
                sol.pop()

        backtrack(0, [])
        return result