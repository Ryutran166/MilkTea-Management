# from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from django.contrib import messages


@login_required
def dashboard(request):
    return render(
        request,
        'users/dashboard.html'
    )


def login_view(request):
    # Nếu user đã login
    if request.user.is_authenticated:
        return redirect('dashboard')

    # Khi submit form
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Xác thực tài khoản
        user = authenticate(
            request,
            username=username,
            password=password
        )

        # Nếu đăng
        if user is not None:
            login(request, user)

            messages.success(
                request,
                'Đăng nhập thành công'
            )
            return redirect('dashboard')

        # Nếu sai
        else:
            messages.error(
                request,
                'Sai tài khoản hoặc mật khẩu'
            )

    return render(
        request,
        'users/login.html'
    )


def register_view(request):
    # Nếu user đã login
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = (request.POST.get('username') or '').strip()
        password1 = request.POST.get('password1') or ''
        password2 = request.POST.get('password2') or ''

        if not username:
            messages.error(request, 'Username không được để trống')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username đã tồn tại')
            return redirect('register')

        if password1 != password2:
            messages.error(request, 'Mật khẩu không khớp')
            return redirect('register')

        if len(password1) < 6:
            messages.error(request, 'Mật khẩu phải ít nhất 6 ký tự')
            return redirect('register')

        # Lưu vào DB (bảng auth_user của PostgreSQL)
        User.objects.create_user(username=username, password=password1)

        messages.success(request, 'Đăng ký thành công. Vui lòng đăng nhập')
        return redirect('login')

    return render(
        request,
        'users/register.html'
    )


def logout_view(request):
    logout(request)
    return redirect('login')

