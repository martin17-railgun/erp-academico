from django.contrib import admin
from .models import Bloque, Variedad, Trabajador, Insumo, Tratamiento, MovimientoInventario, Cosecha, ClasificacionCosecha

@admin.register(Bloque)
class BloqueAdmin(admin.ModelAdmin):
    list_display = ('codigo','nombre','superficie_ha')
    search_fields = ('codigo','nombre')

@admin.register(Variedad)
class VariedadAdmin(admin.ModelAdmin):
    search_fields = ('nombre',)

@admin.register(Trabajador)
class TrabajadorAdmin(admin.ModelAdmin):
    list_display = ('codigo','nombre','tarifa_tallo')
    search_fields = ('nombre','codigo')

@admin.register(Insumo)
class InsumoAdmin(admin.ModelAdmin):
    list_display = ('codigo','nombre','categoria','stock','stock_minimo','costo_unitario','activo')
    list_filter = ('categoria','activo')
    search_fields = ('codigo','nombre')
    def get_readonly_fields(self, request, obj=None):
        # Una vez creado, las existencias deben cambiar mediante operaciones trazables.
        return ('stock',) if obj is not None else ()

@admin.register(Tratamiento)
class TratamientoAdmin(admin.ModelAdmin):
    list_display = ('id','fecha','bloque','insumo','cantidad','costo_total', 'registrado_por')
    readonly_fields = ('fecha','bloque','trabajador','insumo','cantidad','costo_unitario_aplicado','costo_total','observacion','registrado_en','registrado_por')
    def has_add_permission(self, request):
        return False  # Operaciones solo por servicio TPS para garantizar reglas.
    def has_delete_permission(self, request, obj=None):
        return False
    def has_change_permission(self, request, obj=None):
        return False

@admin.register(MovimientoInventario)
class MovimientoAdmin(admin.ModelAdmin):
    list_display = ('id','tratamiento','insumo','cantidad','stock_anterior','stock_posterior', 'registrado_por')
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(Cosecha)
class CosechaAdmin(admin.ModelAdmin):
    list_display = ('id','fecha','bloque','trabajador','variedad','tallos','costo_mano_obra','registrado_por')
    readonly_fields = ('fecha','bloque','trabajador','variedad','tallos','costo_mano_obra','registrado_en','registrado_por')
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ClasificacionCosecha)
class ClasificacionCosechaAdmin(admin.ModelAdmin):
    list_display = ('id', 'cosecha', 'categoria', 'cantidad', 'registrado_por')
    readonly_fields = ('cosecha', 'categoria', 'cantidad', 'observacion', 'registrado_por', 'registrado_en')

    def has_add_permission(self, request):
        return False  # Debe usarse el servicio que controla el total clasificado.

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
