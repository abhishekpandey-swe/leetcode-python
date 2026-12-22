class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - ord('a')] += 1

        cnt.sort()
        # Keep the k most frequent types; delete the rest
        return sum(cnt[:26 - k])