from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# accounts/views.py
from django.contrib.auth.views import LoginView




def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        if password != password2:
            messages.error(request, "Şifreler uyuşmuyor.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Bu kullanıcı adı zaten alınmış.")
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            messages.success(request, "Kayıt başarılı. Giriş yapabilirsiniz.")
            return redirect("accounts:login")

    return render(request, "accounts/register.html")






class CustomLoginView(LoginView):
    template_name = "accounts/login.html"  # Senin dosyanın yolu

    def get_success_url(self):
        return self.get_redirect_url() or "/"


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Hoş geldin, {user.username} 🌿")
            next_url = request.GET.get("next", "home:home")
            return redirect(next_url)
        else:
            messages.error(request, "Kullanıcı adı veya şifre hatalı.")
    return render(request, "accounts/login.html")

# accounts/views.py
from django.contrib.auth.views import LoginView

class CustomLoginView(LoginView):
    template_name = "accounts/login.html"  # senin dosyanın yolu




def logout_view(request):
    if request.method in ["POST", "GET"]:  # 👈 GET isteğini de kabul et
        logout(request)
        messages.info(request, "Başarıyla çıkış yaptın 👋")
        return redirect("home:home")
    else:
        return redirect("home:home")

