from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^(?P<service_name>[a-z-]+)/(?P<path>.*)$', views.proxy_request, name='proxy_request'),
    re_path(r'^(?P<service_name>[a-z-]+)/?$', views.proxy_request, kwargs={'path': ''}, name='proxy_request_root'),
]
