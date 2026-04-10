from django         import forms
from django.forms   import inlineformset_factory
from app_avaliacao.models   import AvaliacaoUnidade, AvaliacaoUnidadeAnexo

class FormAvaliacaoUnidade(forms.ModelForm):
    class Meta:
        model = AvaliacaoUnidade
        fields = [
            'expectativa_pontuacao',
            'observacao_unidade',           
        ]

        widgets = {
            'expectativa_pontuacao':    forms.NumberInput(attrs={'class': 'form-control'}),
            'observacao_unidade':       forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

AnexoFormSet = inlineformset_factory(
    AvaliacaoUnidade,                   # Modelo Pai
    AvaliacaoUnidadeAnexo,              # Modelo Filho
    fields=['nome_arquivo', 'arquivo'],
    extra=1,                            # Quantos formulários vazios aparecem por padrão
    can_delete = True                   # Permite que a unidade remova um anexo enviado por engano
)