"""Alta segura: solicita contraseña por consola, sin claves predefinidas."""
from getpass import getpass
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from floricola.roles import ROLES_OPERATIVOS


class Command(BaseCommand):
    help = 'Crea usuario operativo y lo asigna exactamente a un grupo.'

    def add_arguments(self, parser):
        parser.add_argument('--usuario', required=True, help='Nombre de usuario único')
        parser.add_argument('--rol', required=True, choices=ROLES_OPERATIVOS)
        parser.add_argument('--email', default='', help='Correo opcional, sin compartir la contraseña')

    def handle(self, *args, **opts):
        User = get_user_model()
        nombre = opts['usuario'].strip()
        if not nombre or User.objects.filter(username=nombre).exists():
            raise CommandError('El usuario está vacío o ya existe. No se modificó ninguna cuenta.')
        try:
            grupo = Group.objects.get(name=opts['rol'])
        except Group.DoesNotExist:
            raise CommandError('Primero ejecuta python manage.py configurar_roles.')
        password = getpass(f'Nueva contraseña para {nombre}: ')
        confirm = getpass('Repite la contraseña: ')
        if password != confirm:
            raise CommandError('Las contraseñas no coinciden; no se creó el usuario.')
        candidate = User(username=nombre, email=opts['email'].strip(), is_staff=False, is_superuser=False)
        try:
            validate_password(password, candidate)
        except ValidationError as exc:
            raise CommandError('Contraseña rechazada: ' + '; '.join(exc.messages))
        candidate.set_password(password)
        candidate.save()
        candidate.groups.add(grupo)
        self.stdout.write(self.style.SUCCESS(f'Usuario {nombre} creado con rol {grupo.name}; sin privilegios de administración.'))
