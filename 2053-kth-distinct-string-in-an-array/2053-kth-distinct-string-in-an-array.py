class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        h = {}

        for i in arr:
            h[i] = h.get(i, 0) + 1

        for i in arr:
            if h[i] == 1:
                k -= 1

                if k == 0:
                    return i

        return ""