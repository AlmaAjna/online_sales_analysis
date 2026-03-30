from product import Product
from product_manager import ProductManager

manager = ProductManager()
# Menjamo laptop u telefon i cenu u 500
p1 = Product("Telefon", 500, 10) 
manager.add_product(p1)

print("Samo prikaz proizvoda:")
manager.display_all_products()
 HEAD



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
 add-cart-functionality
