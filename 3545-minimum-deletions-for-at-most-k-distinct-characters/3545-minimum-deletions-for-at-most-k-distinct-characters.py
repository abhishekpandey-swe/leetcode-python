from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = list(Counter(s).values())
        m = len(freq)
        if m <= k:
            return 0
        
        best_keep = 0
        
        from itertools import combinations
        for kept in combinations(range(m), k):
            best_keep = max(best_keep, sum(freq[i] for i in kept))
        
        return sum(freq) - best_keep