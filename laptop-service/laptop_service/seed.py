import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'laptop_service.settings')
django.setup()

from app.models import Laptop
def run():
    if not Laptop.objects.exists():
        print("Seeding laptops...")
        Laptop.objects.create(name="MacBook Pro M2", brand="Apple", cpu="M2", ram="16GB", storage="512GB SSD", price=1500.0, stock_quantity=20, description="MacBook Pro 13-inch")
        Laptop.objects.create(name="ThinkPad X1 Carbon", brand="Lenovo", cpu="i7", ram="16GB", storage="1TB SSD", price=1400.0, stock_quantity=15, description="Laptop doanh nhân")
        Laptop.objects.create(name="ROG Strix G15", brand="ASUS", cpu="Ryzen 7", ram="16GB", storage="512GB SSD", price=1200.0, stock_quantity=30, description="Laptop Gaming")

if __name__ == '__main__':
    run()
