class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        counts = Counter(bulbs)
        return [b for b in range(1, 101) if counts[b] % 2 == 1]