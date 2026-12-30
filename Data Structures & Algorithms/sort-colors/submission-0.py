from collections import Counter
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # 0 : 1. 1 : 2, 2 : 1 
        c = Counter(nums)
        zero_count = c[0]
        one_count = c[1]
        two_count = c[2]
        i = 0
        j = zero_count
        k = len(nums)-1
        for count in range (zero_count):
            while nums[count] != 0:
                if nums[count] == 1:
                    nums[count], nums[j] = nums[j], nums[count]
                    j += 1
                else:
                    nums[count], nums[k] = nums[k], nums[count]
                    k -= 1
        for count in range (j, zero_count + one_count):
            while nums[count] != 1:
                nums[j], nums[k] = nums[k], nums[j]
                j += 1
                k -= 1
       
        


        