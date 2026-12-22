class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values())
        if len(freqs) <= k:
            return 0
        return sum(freqs[: len(freqs) - k])