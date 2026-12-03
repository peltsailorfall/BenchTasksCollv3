# Product Catalog Task
# Implemented task from junteng_dev branch

class ProductCatalog:
    def __init__(self):
        self.products = []
    
    def add_product(self, product):
        self.products.append(product)
    
    def list_products(self):
        return self.products
