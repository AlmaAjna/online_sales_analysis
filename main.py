from product import Product
from product_manager import ProductManager

manager = ProductManager()
manager.add_product(Product("Laptop", 1200, 5))
manager.add_product(Product("Mis", 25, 20))
manager.add_product(Product("Tastatura", 45, 10))

print("Dostupni proizvodi:")
manager.display_all_products()
print(f"Ukupna vrednost inventara: {manager.total_inventory_value()}")
from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()
p1 = Product("Laptop", 1000, 5)
p2 = Product("Mis", 20, 10)
p3 = Product("Tastatura", 50, 7)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

# Logika za korpu
korpa = Cart()
korpa.add_to_cart(p1)
korpa.add_to_cart(p2)
korpa.add_to_cart(p3)

korpa.display_cart()
print(f"Ukupna vrednost za naplatu: {korpa.calculate_total()}")