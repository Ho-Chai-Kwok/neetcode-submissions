class Solution:
    def checkValidString(self, s: str) -> bool:
        opened = []
        star = []
        for i,c in enumerate(s):
            if c == "(":
                opened.append(i)
            elif c == "*":
                star.append(i)
            else:
                if not opened and not star:
                    return False
                if opened:
                    opened.pop()
                else:
                    star.pop()

        while opened and star:
            if opened.pop() > star.pop():
                return False

        return not opened
            



        