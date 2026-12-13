class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []
        for i in range(len(s)):
            if s[i].isalpha():
                res.append(s[i])
            else:
                # Convert digit character to number, add to previous character's ASCII code
                res.append(chr(ord(s[i - 1]) + int(s[i])))
        return "".join(res)