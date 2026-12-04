class Solution(object):
    def removeDuplicates(self, nums):
        k = 2
        i = 2
        j = 2
        while j<len(nums):
            if nums[j] != nums[i-2]:
                nums[i] = nums[j]
                k+=1
                i+=1
                j+=1
            else:
                j+=1
        return k