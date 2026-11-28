import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dt = {}

        for n in nums:
            dt[n] = 1 + dt.get(n, 0)
        
        hp = []
        for num, c in dt.items():
            heapq.heappush(hp, (c, num))
            if len(hp)>k:
                heapq.heappop(hp)


        return [a[1] for a in hp]

        