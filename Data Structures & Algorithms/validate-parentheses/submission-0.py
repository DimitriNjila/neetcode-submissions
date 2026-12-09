class Solution:
    def isValid(self, s: str) -> bool:
        # Essentially what im thinking here is you take the first half of your str, and you check whether the other half is equal to the opposite of the first half. 

        if len(s) % 2 != 0:
            return False

        stack = []

        closeToOpen = {')': '(', ']': '[', '}': '{'}

        for character in s:
            if character in closeToOpen:
                if stack and stack[-1] == closeToOpen[character]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(character)
        return True if not stack else False

        
        