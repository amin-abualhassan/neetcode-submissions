from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # return [x[0] for x in Counter(nums).most_common(k) ]

        dt = {}

        for n in nums:
            dt[n] = 1 + dt.get(n, 0)
        
        top = []
        for num, c in dt.items():
            top.append((num, c))
            top.sort(key=lambda x:x[1])
            if len(top)>k:
                top = top[-k:]


        return [a[0] for a in top]

        