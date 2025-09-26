from django.shortcuts import render, redirect
from .models import Reserva, Quarto
from .forms import ReservaForm  # Vamos criar um formulário para reservas
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import UserForm, PerfilForm
from .models import Perfil

def pagina_principal(request):
    return render(request, 'reserva/pagina_principal.html')

def fazer_reserva(request):
    if request.method == 'POST':
        form = ReservaForm(request.POST)
        if form.is_valid():
            reserva = form.save(commit=False)
            reserva.cliente = request.user.cliente  # Pegando o cliente logado
            reserva.save()
            return redirect('reserva:reservas')  # Redireciona para as reservas feitas
    else:
        form = ReservaForm()
    return render(request, 'reserva/fazer_reserva.html', {'form': form})

def consultar_reservas(request):
    reservas = Reserva.objects.filter(cliente=request.user.cliente)
    return render(request, 'reserva/consultar_reservas.html', {'reservas': reservas})
from django.shortcuts import render

def cadastro_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password != password2:
            messages.error(request, 'As senhas não coincidem.')
            return redirect('reserva:cadastro')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Nome de usuário já existe.')
            return redirect('reserva:cadastro')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, 'Usuário cadastrado com sucesso! Faça login.')
        return redirect('reserva:login')

    return render(request, 'reserva/cadastro.html')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')  # ou outra página após login
    else:
        form = AuthenticationForm()
    return render(request, 'reserva/login.html', {'form': form})

@login_required
def home_view(request):
    return render(request, 'reserva/home.html')

def sobre_view(request):
    return render(request, 'reserva/sobre.html')

@login_required
def perfil_view(request):
    perfil, created = Perfil.objects.get_or_create(user=request.user)
    return render(request, 'reserva/perfil.html', {'perfil': perfil})

@login_required
def perfil_edit_view(request):
    perfil, created = Perfil.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=request.user)
        perfil_form = PerfilForm(request.POST, request.FILES, instance=perfil)
        if user_form.is_valid() and perfil_form.is_valid():
            user_form.save()
            perfil_form.save()
            messages.success(request, 'Perfil atualizado com sucesso.')
            return redirect('reserva:perfil')
    else:
        user_form = UserForm(instance=request.user)
        perfil_form = PerfilForm(instance=perfil)

    context = {
        'user_form': user_form,
        'perfil_form': perfil_form,
    }
    return render(request, 'reserva/perfil_edit.html', context)

from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('reserva:login')