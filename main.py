from product import Product
from product_manager import ProductManager

manager = ProductManager()
manager.add_product(Product("Laptop", 1200, 5))
manager.add_product(Product("Mis", 25, 20))
manager.add_product(Product("Tastatura", 45, 10))

print("Dostupni proizvodi:")
manager.display_all_products()
print(f"Ukupna vrednost inventara: {manager.total_inventory_value()}")