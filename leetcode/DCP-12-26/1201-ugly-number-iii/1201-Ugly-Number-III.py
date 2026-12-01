from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return (x // gcd(x, y)) * y

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count_ugly(limit: int) -> int:
            return (
                limit // a
                + limit // b
                + limit // c
                - limit // ab
                - limit // bc
                - limit // ac
                + limit // abc
            )

        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if count_ugly(mid) >= n:
                hi = mid
            else:
                lo = mid + 1

        return lo