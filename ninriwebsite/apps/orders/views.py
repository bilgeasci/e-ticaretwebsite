from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Order


@login_required
def my_orders(request):
    # Sadece login olan kullanıcının siparişlerini getir
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/my_orders.html', {'orders': orders})

@login_required
def checkout(request):
    # Fake payment: ödeme başarılı varsayalım
    if request.method == "POST":
        # Ödeme bilgileri ile order oluştur
        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            postal_code=request.POST.get('postal_code'),
            total_price=99.90,  # örnek sabit fiyat
            paid=True,
        )
        return redirect('cart:payment_success')

    return render(request, 'cart/checkout.html')

@login_required
def payment_success(request):
    return render(request, 'cart/payment_success.html')