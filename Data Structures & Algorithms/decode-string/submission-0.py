class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for i in range (len(s)):
            if s[i] != "]":
                stack.append(s[i])
            else:
                substr = ""
                while stack[-1] != "[":
                    substr = stack.pop() + substr
                stack.pop()

                times = ""
                while stack and stack[-1].isdigit():
                    times = stack.pop() + times
                stack.append(int(times) * substr)
                
            



        return "".join(stack)
        