class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        dsu = DSU(n)
        ans: list[bool] = []

        for u, v in requests:
            ru, rv = dsu.find(u), dsu.find(v)
            if ru == rv:
                ans.append(True)
                continue

            allowed = True
            for x, y in restrictions:
                rx, ry = dsu.find(x), dsu.find(y)
                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    allowed = False
                    break

            if allowed:
                dsu.union(ru, rv)
                ans.append(True)
            else:
                ans.append(False)

        return ans