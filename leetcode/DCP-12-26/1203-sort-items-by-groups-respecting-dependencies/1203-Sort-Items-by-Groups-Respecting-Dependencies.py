from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        total_groups = m
        for i in range(n):
            if group[i] == -1:
                group[i] = total_groups
                total_groups += 1

        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_adj: list[list[int]] = [[] for _ in range(total_groups)]
        group_indeg = [0] * total_groups

        for v in range(n):
            for u in beforeItems[v]:
                item_adj[u].append(v)
                item_indeg[v] += 1
                if group[u] != group[v]:
                    group_adj[group[u]].append(group[v])
                    group_indeg[group[v]] += 1

        def topo_sort(adj: list[list[int]], indeg: list[int]) -> list[int]:
            q = deque(i for i, deg in enumerate(indeg) if deg == 0)
            order: list[int] = []
            while q:
                curr = q.popleft()
                order.append(curr)
                for nxt in adj[curr]:
                    indeg[nxt] -= 1
                    if indeg[nxt] == 0:
                        q.append(nxt)
            return order if len(order) == len(adj) else []

        item_order = topo_sort(item_adj, item_indeg)
        if not item_order:
            return []

        group_order = topo_sort(group_adj, group_indeg)
        if not group_order:
            return []

        grouped_items: list[list[int]] = [[] for _ in range(total_groups)]
        for item in item_order:
            grouped_items[group[item]].append(item)

        res: list[int] = []
        for g in group_order:
            res.extend(grouped_items[g])
        return res