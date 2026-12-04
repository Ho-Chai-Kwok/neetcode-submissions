from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                order = ord(c) - ord("a")
                count[order] += 1
            
            dic[tuple(count)].append(s)

        return list(dic.values())
        