class Solution:
    def minimumBuckets(self, hamsters: str) -> int:

        n = len(hamsters)
        count = 0

        a = list(hamsters)

        for i in range(n):

            if a[i] == 'H':

                if i > 0 and a[i-1] == 'B':
                    continue

                elif i < n-1 and a[i+1] == '.':
                    a[i+1] = 'B'
                    count += 1

                elif i > 0 and a[i-1] == '.':
                    a[i-1] = 'B'
                    count += 1

                else:
                    return -1

        return count