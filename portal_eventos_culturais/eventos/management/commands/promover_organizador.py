from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User, Group

class Command(BaseCommand):
    help = "Adiciona um usuário existente ao grupo Organizador."

    def add_arguments(self, parser):
        parser.add_argument("username")

    def handle(self, *args, **options):
        try:
            usuario = User.objects.get(username=options["username"])
            grupo = Group.objects.get(name="Organizador")
        except (User.DoesNotExist, Group.DoesNotExist) as erro:
            raise CommandError("Usuário ou grupo não encontrado. Rode setup_organizador e confira o username.")
        usuario.groups.add(grupo)
        self.stdout.write(self.style.SUCCESS(f"{usuario.username} agora é Organizador."))
