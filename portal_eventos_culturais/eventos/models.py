from django.conf import settings
from django.db import models

class Evento(models.Model):
    class Status(models.TextChoices):
        PLANEJADO = "planejado", "Planejado"
        PUBLICADO = "publicado", "Publicado"
        ENCERRADO = "encerrado", "Encerrado"

    titulo = models.CharField("título", max_length=150)
    descricao = models.TextField("descrição")
    categoria = models.CharField("categoria", max_length=80)
    imagem = models.ImageField(upload_to="eventos/", blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PLANEJADO)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["titulo"]
        verbose_name = "Evento"
        verbose_name_plural = "Eventos"

    def __str__(self):
        return self.titulo


class Sessao(models.Model):
    class Status(models.TextChoices):
        ABERTA = "aberta", "Aberta"
        LOTADA = "lotada", "Lotada"
        ENCERRADA = "encerrada", "Encerrada"
        CANCELADA = "cancelada", "Cancelada"

    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name="sessoes")
    data = models.DateField()
    horario = models.TimeField()
    local = models.CharField(max_length=180)
    vagas = models.PositiveIntegerField(default=20)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ABERTA)

    class Meta:
        ordering = ["data", "horario"]
        verbose_name = "Sessão"
        verbose_name_plural = "Sessões"

    def __str__(self):
        return f"{self.evento.titulo} - {self.data:%d/%m/%Y} {self.horario:%H:%M}"


class Inscricao(models.Model):
    class Status(models.TextChoices):
        ATIVA = "ativa", "Ativa"
        CANCELADA = "cancelada", "Cancelada"

    participante = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="inscricoes"
    )
    sessao = models.ForeignKey(Sessao, on_delete=models.CASCADE, related_name="inscricoes")
    data_inscricao = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=15, choices=Status.choices, default=Status.ATIVA)

    class Meta:
        ordering = ["-data_inscricao"]
        constraints = [
            models.UniqueConstraint(fields=["participante", "sessao"], name="inscricao_unica_por_participante_sessao")
        ]
        verbose_name = "Inscrição"
        verbose_name_plural = "Inscrições"

    def __str__(self):
        return f"{self.participante.username} - {self.sessao}"
