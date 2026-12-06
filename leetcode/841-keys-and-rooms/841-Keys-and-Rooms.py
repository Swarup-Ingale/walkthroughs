from collections import deque

class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        n = len(rooms)
        visited = [False] * n
        visited[0] = True
        q: deque[int] = deque([0])
        count = 1

        while q:
            curr = q.popleft()
            for key in rooms[curr]:
                if not visited[key]:
                    visited[key] = True
                    count += 1
                    q.append(key)

        return count == n