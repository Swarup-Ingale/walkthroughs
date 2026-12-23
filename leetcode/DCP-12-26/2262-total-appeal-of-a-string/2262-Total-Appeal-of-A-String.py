class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        p = [-1] * 26
        a = 0

        for i, c in enumerate(s):
            k = ord(c) - 97
            a += (i - p[k]) * (n - i)
            p[k] = i

        return a