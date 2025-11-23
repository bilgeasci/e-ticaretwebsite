

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage
from django.contrib.auth import authenticate, login

def home(request):
    return render(request, 'home/home.html')



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Hoş geldin, {user.username} 🌿')
            return redirect('home:home')
        else:
            messages.error(request, 'Kullanıcı adı veya şifre hatalı.')

    return render(request, 'accounts/login.html')





def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name, email=email, subject=subject, message=message
        )
        messages.success(request, "Mesajınız başarıyla gönderildi!")
        return redirect("home:contact")

    return render(request, "home/contact.html")