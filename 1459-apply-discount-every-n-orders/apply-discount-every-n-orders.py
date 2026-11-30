class Cashier(object):

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.count = 0
        self.price = {}

        for i in range(len(products)):
            self.price[products[i]] = prices[i]

    def getBill(self, product, amount):
        self.count += 1
        total = 0

        for i in range(len(product)):
            total += self.price[product[i]] * amount[i]

        if self.count % self.n == 0:
            total = total - (total * self.discount / 100.0)

        return total