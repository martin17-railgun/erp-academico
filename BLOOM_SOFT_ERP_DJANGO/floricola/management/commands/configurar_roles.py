"""Inicializa grupos y permisos de Bloom Soft. No crea usuarios ni contraseñas."""
from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand, CommandError
from floricola.roles import ROLES


class Command(BaseCommand):
    help = 'Crea o actualiza los grupos y su matriz de permisos (idempotente).'

    def handle(self, *args, **options):
        for nombre, codigos in ROLES.items():
            grupo, _ = Group.objects.get_or_create(name=nombre)
            qs = Permission.objects.filter(content_type__app_label='floricola', codename__in=codigos)
            permisos = list(qs)
            presentes = {p.codename for p in permisos}
            faltantes = sorted(set(codigos) - presentes)
            if faltantes:
                raise CommandError(
                    f'No existen estos permisos: {faltantes}. Ejecuta python manage.py migrate primero.'
                )
            # Vuelve a una matriz conocida; los permisos extra añadidos a estos grupos se retiran.
            grupo.permissions.set(permisos)
            self.stdout.write(self.style.SUCCESS(f'{nombre}: {len(permisos)} permisos asignados.'))
        self.stdout.write('Listo. Las cuentas anteriores no han sido eliminadas ni modificadas.')
