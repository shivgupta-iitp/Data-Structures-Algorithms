class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        n = len(prices)
        buying = prices[0]  # track minimum price so far
        profit = 0  # stores maximum profit

        for day in range(1, n):  # go through each day
            selling = prices[day]  # treat current day as selling day

            buying = min(buying, prices[day])  # update best buy price
            profit = max(profit, selling - buying)  # update max profit

        return profit
