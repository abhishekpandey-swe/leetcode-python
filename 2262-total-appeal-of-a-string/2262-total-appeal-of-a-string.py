class Solution:
    def appealSum(self, s: str) -> int:
        ans = 0
        t = 0
        pos = [-1] * 26  # last occurrence index of each character
        
        for i, c in enumerate(s):
            idx = ord(c) - ord('a')
            t += i - pos[idx]   # new appeal contributed to substrings ending at i
            ans += t
            pos[idx] = i
        
        return ans