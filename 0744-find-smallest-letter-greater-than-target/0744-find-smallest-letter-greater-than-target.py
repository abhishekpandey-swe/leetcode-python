class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        ans = letters[0]
        found = False
        for c in letters:
            if c > target:
                if not found or c < ans:
                    ans = c
                    found = True
        return ans
        