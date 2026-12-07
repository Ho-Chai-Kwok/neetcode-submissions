class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        count = Counter(hand)
        for c in sorted(count):
            while count[c]:
                for i in range (c, c + groupSize):
                    if count[i] == 0:
                        return False
                    count[i] -= 1
        return True

        