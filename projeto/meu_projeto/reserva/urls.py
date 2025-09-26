from django.urls import path
from . import views

app_name = 'reserva'

urlpatterns = [
    path('', views.home_view, name='home'),  # Página inicial
    path('sobre/', views.sobre_view, name='sobre'),  # Página "Sobre"

    path('cadastro/', views.cadastro_view, name='cadastro'),  # Rota de cadastro
    path('login/', views.login_view, name='login'),  # Rota de login
    path('logout/', views.logout_view, name='logout'),  # Rota de logout

    path('perfil/', views.perfil_view, name='perfil'),  # Exibe perfil
    path('perfil/editar/', views.perfil_edit_view, name='perfil_edit'),  # Edita perfil

    path('fazer-reserva/', views.fazer_reserva, name='fazer_reserva'),  # Rota de reserva
    path('consultar-reservas/', views.consultar_reservas, name='consultar_reservas'),  # Consulta reservas
]
