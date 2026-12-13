
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        h = {}

        for a, b in mappings:
            if a not in h:
                h[a] = set()
            h[a].add(b)

        n = len(s)
        m = len(sub)

        
        for i in range(n - m + 1):
            flag = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if sub[j] in h and s[i + j] in h[sub[j]]:
                    continue

                flag = False
                break

            if flag:
                return True

        return False
