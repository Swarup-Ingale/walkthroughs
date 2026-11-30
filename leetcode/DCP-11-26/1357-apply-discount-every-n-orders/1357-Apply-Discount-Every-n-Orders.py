class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        subtotal = 0
        for prod_id, qty in zip(product, amount):
            subtotal += self.price_map[prod_id] * qty

        if self.customers % self.n == 0:
            return subtotal * ((100 - self.discount) / 100.0)
        return float(subtotal)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)