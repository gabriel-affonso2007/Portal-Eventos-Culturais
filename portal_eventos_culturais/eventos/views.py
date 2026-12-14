from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import AuthenticationForm
from django.db import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import CadastroForm, EventoForm
from .models import Evento, Sessao, Inscricao

def home(request):
    ultimo_id = request.session.get("ultimo_evento_id")
    ultimo_evento = Evento.objects.filter(pk=ultimo_id).first() if ultimo_id else None
    eventos = Evento.objects.filter(status=Evento.Status.PUBLICADO)[:3]
    preferencia = request.COOKIES.get("categoria_preferida", "")
    return render(request, "eventos/home.html", {
        "eventos": eventos, "ultimo_evento": ultimo_evento, "preferencia": preferencia
    })

def lista_eventos(request):
    eventos = Evento.objects.filter(status=Evento.Status.PUBLICADO)
    categoria = request.GET.get("categoria", "").strip()
    if categoria:
        eventos = eventos.filter(categoria__icontains=categoria)
    resposta = render(request, "eventos/lista_eventos.html", {"eventos": eventos, "categoria": categoria})
    if categoria:
        resposta.set_cookie("categoria_preferida", categoria, max_age=60 * 60 * 24 * 30, samesite="Lax")
    return resposta

def detalhe_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk, status=Evento.Status.PUBLICADO)
    request.session["ultimo_evento_id"] = evento.pk
    return render(request, "eventos/detalhe_evento.html", {"evento": evento})

def cadastro(request):
    if request.user.is_authenticated:
        return redirect("eventos:home")
    form = CadastroForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        usuario = form.save()
        login(request, usuario)
        messages.success(request, "Conta criada! Boas-vindas ao portal.")
        return redirect("eventos:home")
    return render(request, "eventos/cadastro.html", {"form": form})

def entrar(request):
    if request.user.is_authenticated:
        return redirect("eventos:home")
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        messages.success(request, "Login realizado com sucesso.")
        return redirect("eventos:home")
    return render(request, "eventos/login.html", {"form": form})

@require_POST
def sair(request):
    from django.contrib.auth import logout
    logout(request)
    messages.info(request, "Você saiu do sistema.")
    return redirect("eventos:home")

@login_required
def minhas_inscricoes(request):
    inscricoes = Inscricao.objects.filter(participante=request.user).select_related("sessao", "sessao__evento")
    return render(request, "eventos/minhas_inscricoes.html", {"inscricoes": inscricoes})

@login_required
@permission_required("eventos.view_evento", raise_exception=True)
def painel_organizador(request):
    eventos = Evento.objects.all()
    return render(request, "eventos/painel.html", {"eventos": eventos, "total": eventos.count()})

@login_required
@permission_required("eventos.add_evento", raise_exception=True)
def criar_evento(request):
    form = EventoForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        evento = form.save()
        messages.success(request, "Evento criado.")
        return redirect("eventos:painel")
    return render(request, "eventos/form_evento.html", {"form": form, "titulo": "Novo evento"})

@login_required
@permission_required("eventos.change_evento", raise_exception=True)
def editar_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    form = EventoForm(request.POST or None, request.FILES or None, instance=evento)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Evento atualizado.")
        return redirect("eventos:painel")
    return render(request, "eventos/form_evento.html", {"form": form, "titulo": "Editar evento"})

@login_required
@permission_required("eventos.delete_evento", raise_exception=True)
def excluir_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == "POST":
        evento.delete()
        messages.success(request, "Evento excluído.")
        return redirect("eventos:painel")
    return render(request, "eventos/confirmar_exclusao.html", {"evento": evento})

@login_required
@require_POST
def inscrever(request, pk):
    sessao = get_object_or_404(Sessao, pk=pk, status=Sessao.Status.ABERTA,
                               evento__status=Evento.Status.PUBLICADO)
    try:
        Inscricao.objects.create(participante=request.user, sessao=sessao)
        messages.success(request, "Inscrição realizada com sucesso.")
    except IntegrityError:
        messages.warning(request, "Você já está inscrito nesta sessão.")
    return redirect("eventos:minhas_inscricoes")
