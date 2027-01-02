class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        visited = defaultdict(int)
        for n in nums:
            count = visited[n] +1
            if count > len(nums) // 2:
                return n 
            else:
                visited[n] = count


