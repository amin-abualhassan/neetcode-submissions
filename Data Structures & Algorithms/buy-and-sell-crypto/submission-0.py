class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices)<=1:
            return 0
        l, r = 0, 1
        best = 0
        while l<len(prices) and r<len(prices):
            if prices[r]-prices[l]>best:
                best = prices[r]-prices[l]
            if prices[r]>prices[l]:
                # l = r
                r += 1
            else:
                l+=1
                r = max(r, l+1)
        return best
