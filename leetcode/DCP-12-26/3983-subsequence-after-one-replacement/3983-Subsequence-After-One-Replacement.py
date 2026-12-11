class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)

        pref = [n] * m
        ti = 0
        for i in range(m):
            while ti < n and t[ti] != s[i]:
                ti += 1
            if ti < n:
                pref[i] = ti
                ti += 1
            else:
                break

        if pref[-1] < n:
            return True

        suff = [-1] * m
        ti = n - 1
        for i in range(m - 1, -1, -1):
            while ti >= 0 and t[ti] != s[i]:
                ti -= 1
            if ti >= 0:
                suff[i] = ti
                ti -= 1
            else:
                break

        for i in range(m):
            left_ok = True if i == 0 else (pref[i - 1] < n)
            right_ok = True if i == m - 1 else (suff[i + 1] >= 0)
            if not (left_ok and right_ok):
                continue

            left_idx = -1 if i == 0 else pref[i - 1]
            right_idx = n if i == m - 1 else suff[i + 1]

            if left_idx + 1 < right_idx:
                return True

        return False