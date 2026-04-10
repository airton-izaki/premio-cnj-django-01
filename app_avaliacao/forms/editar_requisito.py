from django                 import forms

from app_avaliacao.models   import Requisito

class EditarRequisito(forms.ModelForm):
    model = Requisito
    fields = [ 'Eixo', 'nome_requisito', 'status' ]

    widgets = {
        'eixo': forms.Select( attrs = {
            'class': 'form-select'
        }),
        'nome_requisito': forms.TextInput( attrs = {
            'class': 'form-control',
            'placeholder': 'Digite o nome do requisito'
        }),
        'status': forms.Select( attrs = {
            'class': 'form-select text-success'
        }),
    }

    labels = {
        'eixo': 'Eixo',
        'nome_requisito': 'Nome do Requisito',
        'status': 'Status',
    }