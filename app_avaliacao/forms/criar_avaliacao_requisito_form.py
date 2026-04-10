from django                 import forms
from django.core.exceptions import NON_FIELD_ERRORS
from app_avaliacao.models   import AvaliacaoRequisito


# ──────────────────────────────────────────────────────────────────
# Form - Avaliação_Requisito
# ──────────────────────────────────────────────────────────────────
class FormAvaliacaoRequisito(forms.ModelForm):
    def clean(self):
        cleaned_data = super().clean()
        requisito = cleaned_data.get('requisito')
        ano = cleaned_data.get('ano')
        print(f"DEBUG FORM: Instance PK: {self.instance.pk}")
        if requisito and ano:
            # Verifica se já existe, mas ignora o próprio registro se for edição
            queryset = AvaliacaoRequisito.objects.filter(requisito = requisito, ano = ano)
            if self.instance and self.instance.pk:
                queryset = queryset.exclude(pk = self.instance.pk)

            if queryset.exists():
                msg = f"O requisito '{requisito}' já possui uma avaliação para o ano {ano}."
                # Adicionamos o erro ao campo 'ano' especificamente
                self.add_error('ano', msg)
        return cleaned_data
        
    
    class Meta:
        model = AvaliacaoRequisito
        fields = [
            'requisito',
            'unidade',
            'ano',
            'alinea',
            'pontuacao_maxima',
            'pontuacao_obtida',
            'detalhes',
            'periodo_referencia',
            'observacoes',
            'comprovacoes',
            'justificativa_cnj',
        ]

        widgets = {
            'requisito':            forms.Select(attrs={'class': 'form-select'}),
            'unidade':              forms.TextInput(attrs={'class': 'form-control'}),
            'ano':                  forms.NumberInput(attrs={'class': 'form-control'}),
            'alinea':               forms.TextInput(attrs={'class': 'form-control'}),
            'pontuacao_maxima':     forms.NumberInput(attrs={'class': 'form-control'}),
            'pontuacao_obtida':     forms.NumberInput(attrs={'class': 'form-control'}),
            'detalhes':             forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'periodo_referencia':   forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'observacoes':          forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'comprovacoes':         forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'justificativa_cnj':    forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),        
        }

        error_messages = {
            NON_FIELD_ERRORS: {
                'unique_together': "Este requisito já foi avaliado neste ano.",
            }
    }



# ──────────────────────────────────────────────────────────────────
# 
# ──────────────────────────────────────────────────────────────────

# ──────────────────────────────────────────────────────────────────
# 
# ──────────────────────────────────────────────────────────────────
