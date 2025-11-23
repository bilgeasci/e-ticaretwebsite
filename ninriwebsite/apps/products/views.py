from django.shortcuts import render
from django.http import Http404

# Geçici ürün verileri
PRODUCTS = [
    {
        "id": 1,
        "name": "Lavanta Katı Parfüm",
        "price": "320 ₺",
        "description": "Rahatlatıcı lavanta notalarıyla gün boyu tazelik.",
        "image": "images/lavender.jpg"
    },
    {
        "id": 2,
        "name": "Sedir Ağacı Esansı",
        "price": "280 ₺",
        "description": "Toprak ve ağaç notalarının güçlü dengesi.",
        "image": "images/cedar.jpg"
    },
    {
        "id": 3,
        "name": "Gül Yağı Elixir",
        "price": "450 ₺",
        "description": "Doğal gül özleriyle zarif ve kalıcı bir koku.",
        "image": "images/rose.jpg"
    },
    {
        "id": 4,
        "name": "Bergamot Mist",
        "price": "310 ₺",
        "description": "Narenciye ferahlığını doğadan tenine taşı.",
        "image": "images/bergamot.jpg"
    },
]

def product_list(request):
    return render(request, "products/product_list.html", {"products": PRODUCTS})

def product_detail(request, id):
    product = next((p for p in PRODUCTS if p["id"] == id), None)
    if not product:
        raise Http404("Ürün bulunamadı.")
    return render(request, "products/product_detail.html", {"product": product})