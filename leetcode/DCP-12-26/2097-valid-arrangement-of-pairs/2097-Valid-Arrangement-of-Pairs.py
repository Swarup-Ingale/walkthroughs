from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj: dict[int, list[int]] = defaultdict(list)
        in_deg: dict[int, int] = defaultdict(int)
        out_deg: dict[int, int] = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        start = pairs[0][0]
        for u in out_deg:
            if out_deg[u] - in_deg[u] == 1:
                start = u
                break

        route: list[int] = []
        stack: list[int] = [start]

        while stack:
            curr = stack[-1]
            if adj[curr]:
                nxt = adj[curr].pop()
                stack.append(nxt)
            else:
                route.append(curr)
                stack.pop()

        route.reverse()

        ans: list[list[int]] = []
        for i in range(len(route) - 1):
            ans.append([route[i], route[i + 1]])
        return ans