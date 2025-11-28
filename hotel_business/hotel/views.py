from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from .models import Service


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            # Если пользователь менеджер или админ - на панель менеджера
            if user.role in ['manager', 'admin']:
                return redirect('manager_panel')
            else:
                return redirect('home')
        else:
            error = "Неправильный логин или пароль"
            return render(request, 'vhod.html', {'error': error})

    return render(request, 'vhod.html')


def logout_view(request):
    logout(request)
    return redirect('home')


def home(request):
    services = Service.objects.all()
    return render(request, 'glavnaya.html', {
        'services': services,
        'user': request.user
    })


# Декоратор для проверки менеджера
def manager_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role not in ['manager', 'admin']:
            return redirect('home')
        return view_func(request, *args, **kwargs)

    return wrapper



@manager_required
def manager_dashboard(request):
    return render(request, 'panel.html')


# Список клиентов
@manager_required
def client_list(request):
    # Временно - пустой список, потом добавим модель Client
    clients = []
    return render(request, 'manager/clients.html', {'clients': clients})