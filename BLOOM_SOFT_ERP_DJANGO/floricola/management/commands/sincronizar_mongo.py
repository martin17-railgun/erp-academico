from django.core.management.base import BaseCommand, CommandError
from django.conf import settings
from floricola.models import Tratamiento
from floricola.mongo_sync import coleccion, documento_tratamiento

class Command(BaseCommand):
    help='Publica los tratamientos ya existentes en MongoDB; idempotente.'

    def handle(self, *args, **kwargs):
        if not settings.MONGO_URI:
            raise CommandError('Falta MONGO_URI en el archivo .env')
        try:
            c=coleccion()
            contador=0
            for pk in Tratamiento.objects.values_list('pk',flat=True).iterator():
                c.replace_one({'_id':str(pk)}, documento_tratamiento(pk),upsert=True)
                contador+=1
            self.stdout.write(self.style.SUCCESS(f'{contador} tratamientos sincronizados.'))
        except Exception as e:
            raise CommandError(f'No fue posible sincronizar MongoDB: {e}') from e
