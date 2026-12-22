class Solution:
    def containsDuplicate(self, a: list[int]) -> bool:
        s=set()
        for i in a:
            if i in s:
                return True
            else:
                s.add(i)
        return False
        