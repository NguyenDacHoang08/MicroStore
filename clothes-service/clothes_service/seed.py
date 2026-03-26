import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clothes_service.settings')
django.setup()

from app.models import Clothes
def run():
    if not Clothes.objects.exists():
        print("Seeding clothes...")
        Clothes.objects.create(name="Áo thun T-Shirt", brand="Nike", size="M", color="Đen", price=25.0, stock_quantity=100, description="Áo thun thể thao thoáng mát")
        Clothes.objects.create(name="Quần Jean", brand="Levi's", size="L", color="Xanh", price=40.0, stock_quantity=50, description="Quần jean nam ống đứng")
        Clothes.objects.create(name="Áo khoác", brand="Adidas", size="XL", color="Trắng", price=60.0, stock_quantity=30, description="Áo khoác gió mùa đông")

if __name__ == '__main__':
    run()
