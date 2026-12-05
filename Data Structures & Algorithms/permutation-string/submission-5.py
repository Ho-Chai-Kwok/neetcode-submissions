class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        s1Count = [0] * 26
        s2Count = [0] * 26
        for i in range (len(s1)):
            s1Count[ord(s1[i]) - ord("a")] +=1
            s2Count[ord(s2[i]) - ord("a")] += 1

        matches = 0
        for i in range (26):
            if s1Count[i] == s2Count[i]:
                matches += 1
        # prev
        l = 0
        # Add 4 Remove 0
        for r in range (len(s1), len(s2)):
            if matches ==26:
                return True
            add = ord(s2[r]) - ord("a")
            removed = ord(s2[l]) - ord("a")
            s2Count[add] += 1
        
            if s1Count[add] == s2Count[add]:
                matches += 1
            elif s1Count[add] + 1 == s2Count[add]:
                matches -= 1
            s2Count[removed] -= 1
            if s1Count[removed] == s2Count[removed]:
                matches += 1
            elif s1Count[removed]-1 == s2Count[removed]:
                matches -= 1

            l += 1
        return matches == 26
            
            

        

