import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'customer_service.settings')
django.setup()

from app.models import Customer
def run():
    if not Customer.objects.exists():
        print("Seeding customers...")
        Customer.objects.create(username="customer1", password="password123", full_name="Nguyen Van A", email="a@gmail.com", phone="0123456789", address="Hanoi")
        Customer.objects.create(username="customer2", password="password123", full_name="Tran Thi B", email="b@gmail.com", phone="0987654321", address="HCM")

if __name__ == '__main__':
    run()
