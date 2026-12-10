class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        count1 = [0] * 26
        count2 = [0] * 26
        for i in range (len(s1)):
            order1 = ord(s1[i]) - ord("a")
            count1[order1] += 1
            order2 = ord(s2[i]) - ord("a")
            count2[order2] += 1

        matched = 0
        for i in range (26):
            if count1[i] == count2[i]:
                matched += 1
        n = len(s1)
        for i in range (len(s1), len(s2)):

            if matched == 26:
                return True
            add = ord(s2[i]) - ord("a")
            count2[add]+=1
            if count2[add] == count1[add]:
                matched += 1
            if count2[add] - 1 == count1[add]:
                matched -= 1
            
            removed = ord(s2[i-n]) - ord("a")
            count2[removed] -= 1
            if count2[removed] == count1[removed]:
                matched += 1
            if count2[removed] + 1 == count1[removed]:
                matched -= 1
        return matched == 26
            
            

        