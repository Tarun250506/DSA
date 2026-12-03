class Solution(object):
    def twoSum(self, nums, target):
        nums.sort()
        i = 0
        j = len(nums)-1

        while i<j:
            total = nums[i] + nums[j]
            if total>target: 
                j -= 1
            elif total<target:
                i += 1
            else:
                return [i+1,j+1]
        print("null")
        