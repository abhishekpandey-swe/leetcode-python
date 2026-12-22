from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())

        drop = len(freq) - k
        if drop <= 0:
            return 0
        return sum(freq[:drop])