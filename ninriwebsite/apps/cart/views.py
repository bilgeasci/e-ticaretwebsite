from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from apps.products.views import PRODUCTS
from apps.orders.models import Order
from django.http import JsonResponse

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    messages.success(request, "Ürün sepete eklendi.")
    # Sepete ekledikten sonra geldiğin sayfaya geri dön
    next_url = request.META.get('HTTP_REFERER', '/')
    return redirect(next_url)


# Sepetten sil
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    key = str(product_id)
    if key in cart:
        del cart[key]
        request.session['cart'] = cart
        messages.success(request, "Ürün sepetten kaldırıldı.")
    else:
        messages.error(request, "Ürün sepetinizde bulunamadı.")
    return redirect(request.META.get('HTTP_REFERER', '/cart/'))

# Adet güncelle
def update_cart_quantity(request, product_id):
    if request.method == 'POST':
        cart = request.session.get('cart', {})
        qty = int(request.POST.get('quantity', 1))
        key = str(product_id)
        if qty > 0:
            cart[key] = qty
        else:
            cart.pop(key, None)
        request.session['cart'] = cart
        return JsonResponse({'success': True})

def cart_count(request):
    cart = request.session.get('cart', {})
    return JsonResponse({'count': sum(cart.values())})




def view_cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    for pid, qty in cart.items():
        product = next((p for p in PRODUCTS if p["id"] == int(pid)), None)
        if product:
            price_int = int(product["price"].replace(" ₺",""))
            subtotal = qty * price_int
            total += subtotal
            cart_items.append({
                "product": product,
                "quantity": qty,
                "subtotal": subtotal
            })
    return render(request, 'cart/cart.html', {'cart_items': cart_items, 'total': total})

@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.error(request, "Sepetiniz boş.")
        return redirect('products:product_list')

    # Sepet özetini hazırla
    cart_items = []
    total = 0
    for pid, qty in cart.items():
        product = next((p for p in PRODUCTS if p["id"] == int(pid)), None)
        if product:
            price_int = int(product["price"].replace(" ₺",""))
            subtotal = qty * price_int
            total += subtotal
            cart_items.append({'product': product, 'quantity': qty, 'subtotal': subtotal})

    if request.method == 'POST':
        # Basit form doğrulama
        full_name = request.POST.get('full_name','').strip()
        email = request.POST.get('email','').strip()
        phone = request.POST.get('phone','').strip()
        address = request.POST.get('address','').strip()
        city = request.POST.get('city','').strip()
        postal_code = request.POST.get('postal_code','').strip()

        errors = []
        if not full_name: errors.append("Ad Soyad girin.")
        if not email: errors.append("Email girin.")
        if not phone: errors.append("Telefon girin.")
        if not address: errors.append("Adres girin.")
        if not city: errors.append("Şehir girin.")
        if not postal_code: errors.append("Posta kodu girin.")

        if errors:
            for e in errors:
                messages.error(request, e)
            # Form hatalarıyla tekrar göster
            return render(request, 'cart/checkout.html', {
                'cart_items': cart_items, 'total': total,
                'full_name': full_name, 'email': email, 'phone': phone,
                'address': address, 'city': city, 'postal_code': postal_code
            })

        # Siparişi kaydet (ödeme öncesi)
        order = Order.objects.create(
            user=request.user,
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            city=city,
            postal_code=postal_code,
            total_price=total,
            paid=False
        )

        # *** Fake ödeme işlemi ***
        # Burada gerçek gateway çağrısı yerine sahte onay veriyoruz.
        # İstersen burada random hata/başarı üretebilirsin.
        payment_success = True

        if payment_success:
            order.paid = True
            order.save()
            request.session['cart'] = {}  # sepeti temizle
            messages.success(request, "Ödeme başarılı. Siparişiniz alındı.")
            return redirect('cart:payment_success')
        else:
            order.delete()
            messages.error(request, "Ödeme sırasında bir hata oluştu. Lütfen tekrar deneyin.")
            return redirect('cart:checkout')

    # GET isteği => formu göster
    return render(request, 'cart/checkout.html', {
        'cart_items': cart_items, 'total': total
    })

@login_required
def payment_success(request):
    return render(request, 'cart/payment_success.html')