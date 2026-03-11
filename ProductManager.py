class ProductManager:
    def __init__(self):
        self.products = []

    # This method calculates the discounted price based on the original price and discount percentage.
    # It returns the final price after applying the discount.
    def calculateDiscount(self, price, discount_percent):
        return price - (price * discount_percent / 100)
