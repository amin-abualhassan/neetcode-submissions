from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # return [x[0] for x in Counter(nums).most_common(k) ]

        dt = {}

        for n in nums:
            dt[n] = 1 + dt.get(n, 0)

        return sorted(dt, reverse=True, key=dt.get)[:k]

        