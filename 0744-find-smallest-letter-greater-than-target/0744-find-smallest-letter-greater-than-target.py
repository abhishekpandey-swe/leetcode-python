class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        for c in letters:
            if c > target:
                return c
        return letters[0]  # wrap around