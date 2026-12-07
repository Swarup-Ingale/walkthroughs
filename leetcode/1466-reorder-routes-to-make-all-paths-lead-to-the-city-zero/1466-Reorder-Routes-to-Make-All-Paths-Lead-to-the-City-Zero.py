from collections import deque


class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        # Store directed edges: (neighbor, cost_if_traversing_from_curr_to_neighbor)
        # If u -> v exists in input, walking u -> v goes away from root 0 (cost 1);
        # walking v -> u goes toward root 0 (cost 0).
        adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v in connections:
            adj[u].append((v, 1))
            adj[v].append((u, 0))

        visited = [False] * n
        visited[0] = True
        q: deque[int] = deque([0])
        changes = 0

        while q:
            curr = q.popleft()
            for nxt, cost in adj[curr]:
                if not visited[nxt]:
                    visited[nxt] = True
                    changes += cost
                    q.append(nxt)

        return changes