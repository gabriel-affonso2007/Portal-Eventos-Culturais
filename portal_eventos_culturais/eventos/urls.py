from django.urls import path
from . import views

app_name = "eventos"
urlpatterns = [
    path("", views.home, name="home"),
    path("eventos/", views.lista_eventos, name="lista_eventos"),
    path("eventos/<int:pk>/", views.detalhe_evento, name="detalhe_evento"),
    path("contas/cadastro/", views.cadastro, name="cadastro"),
    path("contas/login/", views.entrar, name="login"),
    path("contas/logout/", views.sair, name="logout"),
    path("minhas-inscricoes/", views.minhas_inscricoes, name="minhas_inscricoes"),
    path("organizador/", views.painel_organizador, name="painel"),
    path("organizador/eventos/novo/", views.criar_evento, name="criar_evento"),
    path("organizador/eventos/<int:pk>/editar/", views.editar_evento, name="editar_evento"),
    path("organizador/eventos/<int:pk>/excluir/", views.excluir_evento, name="excluir_evento"),
    path("inscrever/<int:pk>/", views.inscrever, name="inscrever"),
]
