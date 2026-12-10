import heapq

class SmallestInfiniteSet:
    def __init__(self):
        self.curr = 1
        self.min_heap: list[int] = []
        self.in_heap: set[int] = set()

    def popSmallest(self) -> int:
        if self.min_heap:
            smallest = heapq.heappop(self.min_heap)
            self.in_heap.remove(smallest)
            return smallest

        val = self.curr
        self.curr += 1
        return val

    def addBack(self, num: int) -> None:
        if num < self.curr and num not in self.in_heap:
            heapq.heappush(self.min_heap, num)
            self.in_heap.add(num)

# Your SmallestInfiniteSet object will be instantiated and called as such:
# obj = SmallestInfiniteSet()
# param_1 = obj.popSmallest()
# obj.addBack(num)