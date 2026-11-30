from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from decimal import Decimal
from .models import Tratamiento, Cosecha, Insumo, ClasificacionCosecha

DATE_FORMAT = '%Y-%m-%d'

class StyleMixin:
    def style_fields(self):
        for f in self.fields.values():
            cls = 'field-input'
            f.widget.attrs['class'] = cls

class TratamientoForm(StyleMixin, forms.ModelForm):
    class Meta:
        model = Tratamiento
        fields = ['fecha', 'bloque', 'trabajador', 'insumo', 'cantidad', 'observacion']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}, format=DATE_FORMAT),
            'cantidad': forms.NumberInput(attrs={'min': '0.01', 'step': '0.01'}),
            'observacion': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Ej. Aplicación preventiva en bloque norte'}),
        }
        labels = {'fecha': 'Fecha de aplicación', 'insumo': 'Insumo aplicado', 'cantidad': 'Cantidad utilizada', 'bloque': 'Bloque de cultivo'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['fecha'].initial = timezone.localdate()
        self.fields['insumo'].queryset = Insumo.objects.filter(activo=True)
        self.style_fields()

    def clean_cantidad(self):
        cantidad = self.cleaned_data['cantidad']
        if cantidad <= 0:
            raise ValidationError('La cantidad debe ser mayor a cero.')
        return cantidad

class CosechaForm(StyleMixin, forms.ModelForm):
    class Meta:
        model = Cosecha
        fields = ['fecha', 'bloque', 'variedad', 'trabajador', 'tallos']
        widgets = {'fecha': forms.DateInput(attrs={'type': 'date'}, format=DATE_FORMAT), 'tallos': forms.NumberInput(attrs={'min': 1})}
        labels = {'tallos': 'Tallos cosechados', 'bloque': 'Bloque de cultivo'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['fecha'].initial = timezone.localdate()
        self.style_fields()

class PeriodoForm(StyleMixin, forms.Form):
    inicio = forms.DateField(label='Desde', widget=forms.DateInput(attrs={'type':'date'}, format=DATE_FORMAT))
    fin = forms.DateField(label='Hasta', widget=forms.DateInput(attrs={'type':'date'}, format=DATE_FORMAT))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        hoy = timezone.localdate()
        self.fields['inicio'].initial = hoy.replace(day=1)
        self.fields['fin'].initial = hoy
        self.style_fields()

    def clean(self):
        data = super().clean()
        if data.get('inicio') and data.get('fin') and data['fin'] < data['inicio']:
            raise ValidationError('La fecha final no puede ser anterior a la inicial.')
        return data

class EscenarioForm(StyleMixin, forms.Form):
    alternativa_a = forms.ModelChoiceField(queryset=Insumo.objects.none(), label='Alternativa A')
    alternativa_b = forms.ModelChoiceField(queryset=Insumo.objects.none(), label='Alternativa B')
    dosis_a = forms.DecimalField(label='Dosis A por bloque', min_value=Decimal('0.01'), max_digits=10, decimal_places=2, initial='2.00')
    dosis_b = forms.DecimalField(label='Dosis B por bloque', min_value=Decimal('0.01'), max_digits=10, decimal_places=2, initial='2.00')
    bloques = forms.IntegerField(label='Número de bloques', min_value=1, max_value=100, initial=3)
    aumento = forms.DecimalField(label='Aumento de dosis (%)', min_value=0, max_value=100, max_digits=5, decimal_places=2, initial='20.00')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        q = Insumo.objects.filter(activo=True, categoria='FUNGICIDA')
        self.fields['alternativa_a'].queryset = q
        self.fields['alternativa_b'].queryset = q
        self.style_fields()
        if not self.is_bound and q.count() >= 2:
            self.fields['alternativa_a'].initial = q[0]
            self.fields['alternativa_b'].initial = q[1]

    def clean(self):
        d = super().clean()
        if d.get('alternativa_a') and d.get('alternativa_b'):
            if d['alternativa_a'].pk == d['alternativa_b'].pk:
                raise ValidationError('Seleccione dos insumos diferentes para comparar.')
            if d['alternativa_a'].unidad != d['alternativa_b'].unidad:
                raise ValidationError('Las alternativas deben utilizar la misma unidad de medida.')
        return d

class EntradaForm(StyleMixin, forms.Form):
    insumo = forms.ModelChoiceField(queryset=Insumo.objects.none(), label='Insumo')
    cantidad = forms.DecimalField(label='Cantidad recibida', min_value=Decimal('0.01'), max_digits=12, decimal_places=2,
                                   widget=forms.NumberInput(attrs={'min': '0.01', 'step': '0.01'}))
    referencia = forms.CharField(label='Referencia de ingreso', max_length=150,
                                 widget=forms.TextInput(attrs={'placeholder':'Ej. Compra PO-2026-001'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['insumo'].queryset = Insumo.objects.filter(activo=True)
        self.style_fields()


class ClasificacionForm(StyleMixin, forms.ModelForm):
    class Meta:
        model = ClasificacionCosecha
        fields = ['cosecha', 'categoria', 'cantidad', 'observacion']
        labels = {'cosecha': 'Cosecha de origen', 'categoria': 'Destino de los tallos', 'cantidad': 'Número de tallos'}
        widgets = {
            'cantidad': forms.NumberInput(attrs={'min': 1, 'step': 1}),
            'observacion': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['cosecha'].queryset = Cosecha.objects.select_related('bloque').all()
        self.style_fields()
