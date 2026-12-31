class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        u, v = edges[0]
        return u if u in edges[1] else v