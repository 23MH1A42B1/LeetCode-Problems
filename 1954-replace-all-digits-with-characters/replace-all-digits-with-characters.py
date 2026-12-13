class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []

        for i in range(len(s)):
            if s[i].isdigit():
                shift = int(s[i])
                ch = chr(ord(s[i-1]) + shift)
                res.append(ch)
            else:
                res.append(s[i])

        return "".join(res)