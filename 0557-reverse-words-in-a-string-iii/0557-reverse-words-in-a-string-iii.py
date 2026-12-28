class Solution:
    def reverseWords(self, s: str) -> str:
        a = list(s)
        i = 0

        for j in range(len(a)):
            if a[j] == " " or j == len(a) - 1:

                left = i
                right = j - 1 if a[j] == " " else j

                while left < right:
                    a[left], a[right] = a[right], a[left]
                    left += 1
                    right -= 1

                i = j + 1

        return "".join(a)