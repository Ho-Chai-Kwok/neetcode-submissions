class Solution:
    def partition(self,nums,left,right):
        mid = (left+right) >>1
        # Switch the mid to left+1 
        nums[mid], nums[left+1] = nums[left+1], nums[mid]

        # Sort the three position to large to small
        if nums[left] < nums[right]:
            nums[left], nums[right] = nums[right], nums[left]
        if nums[left+1] < nums[right]:
            nums[left+1], nums[right] = nums[right], nums[left+1]
        if nums[left] < nums[left+1]:
            nums[left+1], nums[left] = nums[left], nums[left+1]
        # Pivot is the medium value from l,r,mid
        pivot = nums[left+1]
        i = left +1
        j = right
        while True:
            while True:
                # Traverse to the right and find the position where nums[position] is smaller than pivot
                i += 1
                if not nums[i] > pivot:
                    break
            while True:
                # Traverse to the left and find the position where nums[position] is larger than pivot
                j -= 1
                if not nums[j] < pivot:
                    break
            
            if i>j:
                # If i crossed j then break
                break
            nums[i], nums[j] = nums[j], nums[i]
        # j will be the last index that is larger than pivot
        # Switch pivot back to its position
        nums[j], nums[left+1] = nums[left+1], nums[j]
        return j

    def quickSelect(self,nums,k):
        left = 0
        right = len(nums)-1
        while True:
            if right <= left +1:
                if right == left + 1 and nums[left] < nums[right]:
                    nums[left], nums[right] = nums[right], nums[left]
                return nums[k]
            
            j = self.partition(nums,left, right)
            if j >= k:
                right= j - 1
            if j <= k:
                left = j + 1
                

    def findKthLargest(self, nums: List[int], k: int) -> int:
        return self.quickSelect(nums, k-1)
        