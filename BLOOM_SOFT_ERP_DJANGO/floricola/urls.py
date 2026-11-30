from django.urls import path
from . import views

urlpatterns = [
    path('',views.inicio,name='inicio'),
    path('produccion/tratamientos/',views.tratamientos,name='tratamientos'),
    path('produccion/tratamientos/nuevo/',views.crear_tratamiento,name='nuevo_tratamiento'),
    path('produccion/cosechas/',views.cosechas,name='cosechas'),
    path('produccion/cosechas/nueva/',views.crear_cosecha,name='nueva_cosecha'),
    path('produccion/clasificaciones/', views.clasificaciones, name='clasificaciones'),
    path('produccion/clasificaciones/nueva/', views.crear_clasificacion, name='nueva_clasificacion'),
    path('inventarios/',views.inventario,name='inventario'),
    path('inventarios/entrada/',views.crear_entrada,name='nueva_entrada'),
    path('gerencia/mis/',views.mis,name='mis'),
    path('gerencia/dss/',views.dss,name='dss'),
    path('evidencias/mongodb/',views.mongodb_evidencias,name='mongo'),
]
