from django.contrib import admin
from django.urls import path, include
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('app.urls')), # REST Proxy urls
    
    # UI Web Interface Routes
    path('', views.shop_view, name='shop'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('cart/', views.cart_view, name='cart'),
    path('staff/', views.staff_dashboard_view, name='staff_dashboard'),
    path('add_to_cart/', views.add_to_cart, name='add_to_cart'),
]
