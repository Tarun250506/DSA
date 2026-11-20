class Solution(object):
    def removeElement(self, nums, val):
        k = 0
        for j in range(0,len(nums)):
            if nums[j] != val:
                nums[k] = nums[j]
                k = k+1
        return k
        