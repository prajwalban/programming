class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        ans = 1

        while ans < n:
            ans = ans * 4

        return ans == n