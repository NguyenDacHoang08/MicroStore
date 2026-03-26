import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'staff_service.settings')
django.setup()

from app.models import Staff
def run():
    if not Staff.objects.exists():
        print("Seeding staffs...")
        Staff.objects.create(username="admin", password="admin123", full_name="Admin System", role="Manager")
        Staff.objects.create(username="staff1", password="password123", full_name="Le Van C", role="Sales")

if __name__ == '__main__':
    run()
