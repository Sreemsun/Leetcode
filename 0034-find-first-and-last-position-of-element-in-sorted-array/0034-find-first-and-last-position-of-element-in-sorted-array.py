class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def helper(flag):
            si, ei, index = 0, len(nums) -1, -1
            while si <= ei :
                mid = (si +ei) // 2
                if nums[mid] == target :
                    index = mid
                    if flag :
                        ei = mid - 1
                    else :
                        si = mid+1
                elif nums[mid] < target:
                    si = mid + 1
                else :
                    ei = mid - 1
            return index
        first = helper(True)
        if first == -1:
            return [-1 , -1]
        second = helper(False)
        return[first,second]