class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        lo, hi = 0, len(letters)          # hi is exclusive
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if letters[mid] <= target:
                lo = mid + 1              # need strictly greater
            else:
                hi = mid
        # lo == len(letters) means no letter > target -> wrap around
        return letters[lo % len(letters)]