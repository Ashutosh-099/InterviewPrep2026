# Link: https://leetcode.com/problems/online-stock-span/
class StockSpanner:

    def __init__(self):
        self.stack = []
        self.prices = []

    def next(self, price: int) -> int:
        self.prices.append(price)
        
        while self.stack and self.stack[-1][0] <= price:
            self.stack.pop()

        if self.stack:
            result = len(self.prices) - self.stack[-1][1] - 1
            self.stack.append((price, len(self.prices) - 1))
            return result
        else:
            self.stack.append((price, len(self.prices) - 1))
            return len(self.prices)

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)