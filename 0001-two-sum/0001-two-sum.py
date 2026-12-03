class Solution(object):
    def twoSum(self, nums, target):

        arr = [(num,i) for i, num in enumerate(nums)]
        #[(3,0),(2,1),(4,2)]
        arr.sort()
        #[(2,1),(3,0),(4,2)]

        i = 0
        j = len(arr)-1

        while i<j:
            total = arr[i][0] + arr[j][0]
            #total = 2+4

            if total < target:
                i += 1
            elif total > target:
                j -= 1
            else:
                return [arr[i][1] , arr[j][1]]
                # returns indices 
        else:
            print("Array invalid")
