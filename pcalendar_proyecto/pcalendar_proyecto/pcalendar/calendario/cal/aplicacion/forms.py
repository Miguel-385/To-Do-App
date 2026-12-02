from django import forms
from .models import Tareas, Estados

class TareasForm(forms.ModelForm):
    class Meta:
        model = Tareas
        fields = ['titulo', 'descripcion', 'fecha_limite', 'estado_nombre']
        labels = {
            'estado_nombre': 'Estado'
        }
        widgets = {
            'fecha_limite': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'})
        }


class EstadoForm(forms.ModelForm):
    class Meta:
        model = Estados
        fields = ['estado_nombre']
