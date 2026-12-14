class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        total = 0

        pyr = [[0] * n for _ in range(m)]
        for r in range(m - 1, -1, -1):
            for c in range(n):
                if grid[r][c] == 1:
                    if r + 1 < m and 0 < c < n - 1:
                        pyr[r][c] = 1 + min(
                            pyr[r + 1][c - 1],
                            pyr[r + 1][c],
                            pyr[r + 1][c + 1],
                        )
                    else:
                        pyr[r][c] = 1
                    total += pyr[r][c] - 1

        inv = [[0] * n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    if r > 0 and 0 < c < n - 1:
                        inv[r][c] = 1 + min(
                            inv[r - 1][c - 1],
                            inv[r - 1][c],
                            inv[r - 1][c + 1],
                        )
                    else:
                        inv[r][c] = 1
                    total += inv[r][c] - 1

        return total