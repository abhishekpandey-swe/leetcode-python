from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.price_map = {prod: price for prod, price in zip(products, prices)}
        self.customer_count = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.customer_count += 1
        subtotal = 0.0
        for pid, amt in zip(product, amount):
            subtotal += self.price_map[pid] * amt
        
        if self.customer_count % self.n == 0:
            return subtotal * (100 - self.discount) / 100
        return subtotal
        