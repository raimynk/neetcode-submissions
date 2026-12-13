class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best=0
        min_price=float("inf")

        for price in prices:
            min_price=min(min_price,price)
            best=max(best,price-min_price)
        return best
            
        