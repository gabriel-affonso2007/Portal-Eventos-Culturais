from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from eventos.models import Evento

class Command(BaseCommand):
    help = "Cria o grupo Organizador com permissões de consulta e CRUD de Evento."

    def handle(self, *args, **options):
        grupo, _ = Group.objects.get_or_create(name="Organizador")
        tipo = ContentType.objects.get_for_model(Evento)
        permissoes = Permission.objects.filter(content_type=tipo, codename__in=[
            "view_evento", "add_evento", "change_evento", "delete_evento"
        ])
        grupo.permissions.set(permissoes)
        self.stdout.write(self.style.SUCCESS("Grupo Organizador configurado."))
