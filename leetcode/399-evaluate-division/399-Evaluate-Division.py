from collections import defaultdict


class Solution:
    def calcEquation(
        self,
        equations: list[list[str]],
        values: list[float],
        queries: list[list[str]],
    ) -> list[float]:
        adj: dict[str, list[tuple[str, float]]] = defaultdict(list)

        for (u, v), val in zip(equations, values):
            adj[u].append((v, val))
            adj[v].append((u, 1.0 / val))

        def dfs(curr: str, target: str, acc: float, visited: set[str]) -> float:
            if curr == target:
                return acc

            visited.add(curr)
            for nxt, weight in adj[curr]:
                if nxt not in visited:
                    res = dfs(nxt, target, acc * weight, visited)
                    if res != -1.0:
                        return res
            return -1.0

        ans: list[float] = []
        for src, dst in queries:
            if src not in adj or dst not in adj:
                ans.append(-1.0)
            elif src == dst:
                ans.append(1.0)
            else:
                ans.append(dfs(src, dst, 1.0, set()))

        return ans