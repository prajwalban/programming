
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        if n > m:
            return False

    
        j = 0
        for i in range(m):
            if j < n and s[j] == t[i]:
                j += 1

        if j == n:
            return True

        left = [-1] * n
        j = 0

        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j < m:
                left[i] = j
                j += 1
            else:
                break

       
        right = [-1] * n
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j >= 0:
                right[i] = j
                j -= 1
            else:
                break

     
        for i in range(n):
            prev = -1 if i == 0 else left[i - 1]
            nxt = m if i == n - 1 else right[i + 1]

            if prev != -1 or i == 0:
                if nxt != -1 or i == n - 1:
                    if prev + 1 < nxt:
                        return True

        return False
