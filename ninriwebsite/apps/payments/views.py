

# Create your views here.
from django.shortcuts import render

def payment_page(request):
    return render(request, 'payments/payment_page.html')