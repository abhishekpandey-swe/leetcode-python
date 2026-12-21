from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            # s1 current position is a digit: try all split methods
            if i < n and s1[i].isdigit():
                k = i
                val = 0
                while k < n and s1[k].isdigit():
                    val = val * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff - val):
                        return True

            # s2 current position is a digit
            elif j < m and s2[j].isdigit():
                k = j
                val = 0
                while k < m and s2[k].isdigit():
                    val = val * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff + val):
                        return True

            # diff == 0: both sides must be letters and equal
            elif diff == 0:
                if i < n and j < m and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)

            # diff > 0: s1 has excess, consume with s1's letter
            elif diff > 0:
                if i < n and s1[i].isalpha():
                    return dfs(i + 1, j, diff - 1)

            # diff < 0: s2 has excess, consume with s2's letter
            elif diff < 0:
                if j < m and s2[j].isalpha():
                    return dfs(i, j + 1, diff + 1)

            return False

        return dfs(0, 0, 0)