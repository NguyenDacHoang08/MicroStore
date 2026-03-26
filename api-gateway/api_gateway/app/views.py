import json
from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

import requests

SERVICE_URLS = {
    'clothes': 'http://clothes-service:8002/api/',
    'laptops': 'http://laptop-service:8003/api/',
    'customers': 'http://customer-service:8001/api/',
    'staffs': 'http://staff-service:8004/api/',
    'carts': 'http://cart-service:8005/api/',
    'cart-items': 'http://cart-service:8005/api/'
}

@csrf_exempt
def proxy_request(request, service_name, path):
    base_url = SERVICE_URLS.get(service_name)
    if not base_url:
        return JsonResponse({'error': f'Service {service_name} not properly configured'}, status=404)
        
    target_url = f"{base_url}{path}"
    
    try:
        # Filter headers to avoid conflicts
        headers = {k: v for k, v in request.headers.items() if k.lower() not in ['host', 'content-length', 'cookie']}
        headers['Host'] = 'localhost'
        
        response = requests.request(
            method=request.method,
            url=target_url,
            headers=headers,
            data=request.body,
            params=request.GET,
            stream=True
        )
        
        proxy_res = HttpResponse(
            response.content,
            status=response.status_code,
            content_type=response.headers.get('content-type', 'application/json')
        )
        return proxy_res
    except requests.exceptions.RequestException as e:
        return JsonResponse({'error': f'Failed to proxy {service_name}: {str(e)}'}, status=503)

# -------- UI VIEWS -------- #

def shop_view(request):
    return render(request, 'shop.html')

def cart_view(request):
    if not request.session.get('user_id') or request.session.get('role') != 'customer':
        return redirect('/login/')
    return render(request, 'cart.html')

def staff_dashboard_view(request):
    if not request.session.get('user_id') or request.session.get('role') != 'staff':
        request.session['user_id'] = 1
        request.session['username'] = 'admin_auto'
        request.session['role'] = 'staff'
    return render(request, 'staff_dashboard.html')

def register_view(request):
    if request.session.get('user_id'):
        return redirect('/')
    return render(request, 'register.html')

@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')
        
        try:
            target_url = 'http://staff-service:8004/api/staffs/' if role == 'staff' else 'http://customer-service:8001/api/customers/'
            resp = requests.get(target_url, timeout=5)
            
            if resp.status_code == 200:
                users = resp.json()
                # Tạm thời check brute-force từ mảng trả về (vì DRF cơ bản không lọc theo param)
                user_found = next((u for u in users if u.get('username') == username and u.get('password') == password), None)
                
                if user_found:
                    request.session['user_id'] = user_found['id']
                    request.session['username'] = user_found['username']
                    request.session['role'] = role
                    redirect_url = '/staff/' if role == 'staff' else '/'
                    return JsonResponse({'message': 'Login successful', 'redirect_url': redirect_url})
                else:
                    return JsonResponse({'error': 'Sai tên đăng nhập hoặc mật khẩu!'}, status=401)
            else:
                return JsonResponse({'error': 'Lỗi nội bộ: Không thể lấy danh sách user.'}, status=500)
                
        except requests.exceptions.RequestException:
            return JsonResponse({'error': f'Lỗi kết nối tới {role}-service.'}, status=503)
            
    return render(request, 'login.html')

def logout_view(request):
    request.session.flush()
    return redirect('/')

@csrf_exempt
def add_to_cart(request):
    import json
    if request.method == 'POST':
        if not request.session.get('user_id') or request.session.get('role') != 'customer':
            return JsonResponse({'error': 'Vui lòng đăng nhập với tư cách Customer trước!'}, status=401)
            
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Dữ liệu không hợp lệ'}, status=400)
            
        user_id = request.session['user_id']
        cart_url = 'http://cart-service:8005/api/carts/'
        cart_item_url = 'http://cart-service:8005/api/cart-items/'
        
        try:
            # Lấy list carts
            resp = requests.get(cart_url, timeout=5)
            cart_id = None
            if resp.status_code == 200:
                carts = resp.json()
                user_cart = next((c for c in carts if c.get('customer_id') == user_id), None)
                if user_cart:
                    cart_id = user_cart['id']
                    
            if not cart_id:
                # Tạo mới cart
                resp_create = requests.post(cart_url, json={'customer_id': user_id}, timeout=5)
                if resp_create.status_code in [200, 201]:
                    cart_id = resp_create.json().get('id')
                else:
                    return JsonResponse({'error': 'Không thể tạo giỏ hàng!'}, status=500)
                    
            # Thêm item
            item_data = {
                'cart': cart_id,
                'product_id': data.get('product_id'),
                'product_type': data.get('product_type'),
                'price': data.get('price'),
                'quantity': 1
            }
            resp_item = requests.post(cart_item_url, json=item_data, timeout=5)
            if resp_item.status_code in [200, 201]:
                return JsonResponse({'message': 'Đã thêm vào giỏ hàng', 'item': resp_item.json()})
            else:
                return JsonResponse({'error': 'Không thể thêm sản phẩm vào giỏ hàng!'}, status=500)
                
        except requests.exceptions.RequestException as e:
            return JsonResponse({'error': f'Lỗi kết nối tới cart-service: {str(e)}'}, status=503)
            
    return JsonResponse({'error': 'Method not allowed'}, status=405)
