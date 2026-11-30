from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.price_map = {prod: price for prod, price in zip(products, prices)}
        self.customer_wait = n

    def getBill(self, product: List[int], amount: List[int]) -> float:
        subtotal = 0.0
        for pid, amt in zip(product, amount):
            subtotal += self.price_map[pid] * amt
        
        self.customer_wait -= 1
        if self.customer_wait == 0:
            self.customer_wait = self.n
            return subtotal * (100 - self.discount) / 100
        return subtotal