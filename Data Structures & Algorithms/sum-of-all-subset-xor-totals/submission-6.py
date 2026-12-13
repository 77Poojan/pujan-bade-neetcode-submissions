class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        self.result = 0
        
        def backtrack(i, num):
            if i == len(nums):
                self.result += num
                return

            backtrack(i + 1, num)
            backtrack(i + 1, num ^ nums[i])

        backtrack(0, nums[0])
        return self.result