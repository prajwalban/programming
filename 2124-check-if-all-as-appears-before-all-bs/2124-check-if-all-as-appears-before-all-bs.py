class Solution:
    def checkString(self, s: str) -> bool:
        flag = False

        for i in s:
            if i == 'b':
                flag = True
            elif i == 'a' and flag:
                return False

        return True