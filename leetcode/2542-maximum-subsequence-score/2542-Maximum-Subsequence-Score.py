class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        pairs = sorted(zip(nums2, nums1), key=lambda x: x[0], reverse=True)

        min_heap: list[int] = []
        top_k_sum = 0
        best = 0

        for n2, n1 in pairs:
            heapq.heappush(min_heap, n1)
            top_k_sum += n1

            if len(min_heap) > k:
                top_k_sum -= heapq.heappop(min_heap)

            if len(min_heap) == k:
                best = max(best, top_k_sum * n2)

        return best