class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        OFFSET = 1000
        STRIDE_J = 2000
        STRIDE_I = (n2 + 1) * STRIDE_J

        visited = bytearray((n1 + 1) * STRIDE_I)
        visited[OFFSET] = 1
        stack: list[tuple[int, int, int]] = [(0, 0, 0)]

        def push(ni: int, nj: int, ndiff: int) -> None:
            idx = ni * STRIDE_I + nj * STRIDE_J + ndiff + OFFSET
            if not visited[idx]:
                visited[idx] = 1
                stack.append((ni, nj, ndiff))

        while stack:
            i, j, diff = stack.pop()

            if i == n1 and j == n2 and diff == 0:
                return True

            if diff == 0:
                if i == n1 or j == n2:
                    continue
                if s1[i].isdigit():
                    val = 0
                    k = i
                    while k < n1 and s1[k].isdigit():
                        val = val * 10 + (ord(s1[k]) - 48)
                        k += 1
                        push(k, j, val)
                elif s2[j].isdigit():
                    val = 0
                    k = j
                    while k < n2 and s2[k].isdigit():
                        val = val * 10 + (ord(s2[k]) - 48)
                        k += 1
                        push(i, k, -val)
                elif s1[i] == s2[j]:
                    push(i + 1, j + 1, 0)

            elif diff < 0:
                if i < n1:
                    if s1[i].isdigit():
                        val = 0
                        k = i
                        while k < n1 and s1[k].isdigit():
                            val = val * 10 + (ord(s1[k]) - 48)
                            k += 1
                            push(k, j, diff + val)
                    else:
                        push(i + 1, j, diff + 1)

            else:  # diff > 0
                if j < n2:
                    if s2[j].isdigit():
                        val = 0
                        k = j
                        while k < n2 and s2[k].isdigit():
                            val = val * 10 + (ord(s2[k]) - 48)
                            k += 1
                            push(i, k, diff - val)
                    else:
                        push(i, j + 1, diff - 1)

        return False