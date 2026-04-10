from django     import forms

from app_avaliacao.models   import AvaliacaoRequisito

class EditarAvaliacaoUnidade(forms.ModelForm):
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
            'justificativa_cnj'
        ]

        widgets = {
            'requisito': forms.Select( attrs = {
                'class': 'form-select'
            }),
            'unidade': forms.TextInput( attrs = {
                'class': 'form-control'
            }),
            'ano': forms.NumberInput( attrs = {
                'class': 'form-control'
            }),
            'alinea': forms.TextInput( attrs = {
                'class': 'form-control'
            }),
            'pontuacao_maxima': forms.NumberInput( attrs = {
                'class': 'form-control'
            }),
            'pontuacao_obtida': forms.NumberInput( attrs = {
                'class': 'form-control'
            }),
            'detalhes': forms.Textarea( attrs = {
                'class': 'form-control',
                'rows': 3
            }),
            'periodo_referencia': forms.Textarea( attrs = {
                'class': 'form-control',
                'rows': 2
            }),
            'observacoes': forms.Textarea( attrs = {
                'class': 'form-control',
                'rows': 3
            }),
            'comprovacoes': forms.Textarea( attrs = {
                'class': 'form-control',
                'rows': 3
            }),
            'justificativa_cnj': forms.Textarea( attrs = {
                'class': 'form-control',
                'rows': 3
            }),
        }

    def clean(self):
        cleaned_data = super().clean()

        maximo = cleaned_data.get("pontuacao_maxima")
        obtida = cleaned_data.get("pontuacao_obtida")

        if maximo is not None and obtida is not None:
            if obtida > maximo:
                raise forms.ValidationError(
                    "A pontuação obtida não pode ser maior que a máxima."
                )

        return cleaned_data