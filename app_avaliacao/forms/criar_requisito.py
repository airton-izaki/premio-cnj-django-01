from django                 import forms
from app_avaliacao.models   import Requisito, Eixo, StatusRequisito

class RequisitoForm(forms.ModelForm):
    class Meta:
        model   =   Requisito
        fields  =   ['eixo', 'nome_requisito', 'status']

        widgets =   {
            'eixo': forms.Select(
                attrs = {
                    'class': 'form-select',
                    'id':    'id_eixo',
                }
            ),
            'nome_requisito': forms.TextInput(
                attrs = {
                    'class':       'form-control',
                    'id':          'id_nome_requisito',
                    'placeholder': 'Digite o nome do requisito',
                    'maxlength':   255,
                }
            ),
            'status': forms.Select(
                attrs = {
                    'class': 'form-select',
                    'id':    'id_status',
                }
            ),
        }

        labels = {
            'eixo':           'Eixo',
            'nome_requisito': 'Nome do Requisito',
            'status':         'Status',
        }
 
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)   
 
        # Garante que o queryset de eixos está ordenado
        self.fields['eixo'].queryset = Eixo.objects.all().order_by('nome')
 
        # Opção vazia amigável para o select de eixo
        self.fields['eixo'].empty_label = 'Selecione um eixo'
 
        # Status padrão já vem do model (ATIVO), mas garante aqui também
        self.fields['status'].initial = StatusRequisito.ATIVO
 
    def clean_nome_requisito(self):
        nome = self.cleaned_data.get('nome_requisito', '')
        if nome:
            nome = nome.strip()
        return nome