import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cart_service.settings')
django.setup()

from app.models import Cart, CartItem
def run():
    if not Cart.objects.exists():
        print("Seeding carts...")
        cart = Cart.objects.create(customer_id=1)
        CartItem.objects.create(cart=cart, product_id=1, product_type="clothes", quantity=2, price=25.0)

if __name__ == '__main__':
    run()
