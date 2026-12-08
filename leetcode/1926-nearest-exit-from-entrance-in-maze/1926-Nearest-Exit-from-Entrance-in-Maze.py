from collections import deque


class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        m, n = len(maze), len(maze[0])
        start_r, start_c = entrance[0], entrance[1]

        visited = [[False] * n for _ in range(m)]
        visited[start_r][start_c] = True

        q: deque[tuple[int, int, int]] = deque([(start_r, start_c, 0)])
        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

        while q:
            r, c, steps = q.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc] and maze[nr][nc] == ".":
                    if nr == 0 or nr == m - 1 or nc == 0 or nc == n - 1:
                        return steps + 1

                    visited[nr][nc] = True
                    q.append((nr, nc, steps + 1))

        return -1