from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.prices = dict(zip(products, prices))
        self.customers = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.customers += 1
        subtotal = 0
        for p, qty in zip(product, amount):
            subtotal += self.prices[p] * qty

        if self.customers % self.n == 0:
            return subtotal * (100 - self.discount) / 100
        return float(subtotal)