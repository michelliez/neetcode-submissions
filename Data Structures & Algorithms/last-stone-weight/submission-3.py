class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        self.maxHeap = [-x for x in stones]
        heapq.heapify(self.maxHeap)
        while len(self.maxHeap) > 1:
            y = -heapq.heappop(self.maxHeap)
            x = -heapq.heappop(self.maxHeap)
            if x < y: 
                heapq.heappush(self.maxHeap, -(y-x))
        return -self.maxHeap[0] if self.maxHeap else 0