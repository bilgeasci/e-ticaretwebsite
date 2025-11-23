from django.contrib import admin
from django.utils import timezone
from django.http import HttpResponse
import csv
from django.core.mail import send_mail
from django.conf import settings
from .models import Order, Address

# --- INLINE ---
class AddressInline(admin.TabularInline):
    model = Address
    extra = 0
    readonly_fields = ('address_line1', 'city', 'postal_code', 'country')

# --- ACTIONS ---

@admin.action(description="Seçili siparişleri İşleniyor olarak işaretle")
def mark_pending(modeladmin, request, queryset):
    queryset.update(status='pending')

@admin.action(description="Seçili siparişleri Kargolandı olarak işaretle ve e‑posta gönder")
def mark_shipped(modeladmin, request, queryset):
    for order in queryset:
        order.status = 'shipped'
        order.shipped_at = timezone.now()
        order.save()
        send_mail(
            subject=f"NinRi — Sipariş #{order.id} kargolandı",
            message=f"Merhaba {order.full_name},\n\nSiparişiniz kargolandı. Takip numarası: {order.tracking_number or 'Yok'}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[order.email],
            fail_silently=True,
        )

@admin.action(description="Seçili siparişleri Teslim Edildi olarak işaretle")
def mark_delivered(modeladmin, request, queryset):
    queryset.update(status='delivered')

@admin.action(description="Seçili siparişleri İptal Et")
def cancel_orders(modeladmin, request, queryset):
    queryset.update(status='cancelled', paid=False)

@admin.action(description="Seçili siparişleri CSV olarak indir")
def export_as_csv(modeladmin, request, queryset):
    field_names = [
        'id','full_name','email','phone','address','city','postal_code',
        'total_price','paid','status','tracking_number','created_at'
    ]
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename=orders_export.csv'
    writer = csv.writer(response)
    writer.writerow(field_names)
    for obj in queryset:
        writer.writerow([getattr(obj, f) for f in field_names])
    return response

# --- ORDER ADMIN ---
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'total_price', 'paid', 'status', 'tracking_number', 'created_at')
    list_filter = ('status', 'paid', 'created_at')
    search_fields = ('id', 'full_name', 'email', 'phone', 'tracking_number')
    actions = [mark_pending, mark_shipped, mark_delivered, cancel_orders, export_as_csv]
    readonly_fields = ('created_at', 'shipped_at')
    inlines = [AddressInline]
    ordering = ('-created_at',)  # en yeni siparişler üstte