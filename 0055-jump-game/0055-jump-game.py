class Solution:
    def canJump(self, nums: list[int]) -> bool:
        maxIndex = 0
        for i in range(len(nums)) :
            if i > maxIndex :
                return False
            currentJump = i + nums[i]
            maxIndex = max(currentJump, maxIndex)
            if maxIndex >= len(nums) - 1:
                return True