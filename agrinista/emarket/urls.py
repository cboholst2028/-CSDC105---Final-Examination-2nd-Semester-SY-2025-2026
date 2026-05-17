from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_page, name='login'),
    path('signup/', views.sign_up, name='signup'),
    path('customer/', views.customer_dashboard, name='customer'),
    path('customer_cart/', views.customer_cart, name='customer_cart'),
    path('customer_order/', views.customer_order, name='customer_order'),
    path('seller/', views.seller_dashboard, name='seller'),
    path('seller_order/', views.seller_order, name='seller_order'),
    path('seller_add/', views.seller_add, name='seller_add'),
]