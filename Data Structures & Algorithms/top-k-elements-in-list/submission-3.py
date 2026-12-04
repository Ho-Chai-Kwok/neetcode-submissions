from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        arr = [[]for i in range(len(nums)+1)] 

        for num, value in count.items():
            arr[value].append(num)

        res = []
        for i in range (len(arr)-1,0,-1):
            for num in arr[i]:
                res.append(num)
            if len(res) == k:
                return res[:k]
        return res
        