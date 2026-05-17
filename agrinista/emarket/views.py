from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'emarket/home.html')

def login_page(request):
    return render(request, 'emarket/login.html')

def sign_up(request):
    return render(request, 'emarket/signup.html')

def customer_dashboard(request):
    return render(request, 'emarket/customer_dashboard.html')

def customer_cart(request):
    return render(request, 'emarket/customer_cart.html')

def customer_order(request):
    return render(request, 'emarket/customer_order.html')

def seller_dashboard(request):
    return render(request, 'emarket/seller_dashboard.html')

def seller_add(request):
    return render(request, 'emarket/seller_add.html')

def seller_order(request):
    return render(request, 'emarket/seller_order.html')

