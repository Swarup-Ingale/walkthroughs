from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        allowed: dict[str, set[str]] = defaultdict(set)
        for old_ch, new_ch in mappings:
            allowed[old_ch].add(new_ch)

        def can_match(src_ch: str, dst_ch: str) -> bool:
            return src_ch == dst_ch or dst_ch in allowed[src_ch]

        for start in range(n - m + 1):
            matched = True
            for j in range(m):
                if not can_match(sub[j], s[start + j]):
                    matched = False
                    break
            if matched:
                return True

        return False