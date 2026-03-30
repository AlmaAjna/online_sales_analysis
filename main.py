from product import Product
from product_manager import ProductManager

manager = ProductManager()
# Menjamo laptop u telefon i cenu u 500
p1 = Product("Telefon", 500, 10) 
manager.add_product(p1)

print("Samo prikaz proizvoda:")
manager.display_all_products()


