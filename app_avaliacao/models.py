import os
from django.db                  import models
from django.core.exceptions     import ValidationError


# ──────────────────────────────────────────────────────────────────
# Tabela - Eixo
# ──────────────────────────────────────────────────────────────────
class Eixo(models.Model):
    id_eixo =   models.AutoField(
        primary_key =   True
    )
    nome =  models.CharField(
        verbose_name = "Eixo",
        max_length = 100,
        unique = True,
        null = False,
        blank = False
    )

    class Meta:
        db_table = 'eixo'
        verbose_name = 'Eixo'
        verbose_name_plural = 'Eixos'

    def __str__(self):
        return self.nome

# ──────────────────────────────────────────────────────────────────
# Tabela - Requisito
# ──────────────────────────────────────────────────────────────────
class StatusRequisito(models.TextChoices):
    ATIVO = 'ATIVO', 'Ativo'
    INATIVO = 'INATIVO', 'Inativo'

class Requisito(models.Model):
    id_requisito = models.AutoField(
        primary_key = True
    )
    eixo = models.ForeignKey(
        Eixo,
        on_delete =     models.RESTRICT,
        db_constraint = True,
        null =          False,
        related_name = 'requisitos'
    )
    nome_requisito = models.CharField(
        verbose_name = "Nome do requisito",
        max_length = 255,
        null = False,
        blank = False
                        
    )
    status = models.CharField(
        verbose_name = "Status",
        max_length = 10,
        choices = StatusRequisito.choices,
        default = StatusRequisito.ATIVO,
        null = False,
        blank = False
    )

    class Meta:
        db_table = 'requisito'
        verbose_name = 'Requisito'
        verbose_name_plural = 'Requisitos'
        constraints = [
            models.UniqueConstraint(
                fields = ['eixo', 'nome_requisito'], 
                name = 'unique_requisito_por_eixo'
            )
        ]

    def __str__(self):
        return f"{self.nome_requisito[:50]}"


# ──────────────────────────────────────────────────────────────────
# Tabela - Avaliação_Requisito
# ──────────────────────────────────────────────────────────────────
class AvaliacaoRequisito(models.Model):
    def clean(self):
        if self.pontuacao_obtida and self.pontuacao_maxima:
            if self.pontuacao_obtida > self.pontuacao_maxima:
                raise ValidationError("A pontuação obtida não pode ser maior que a máxima.")

    id_avaliacao = models.AutoField(
        primary_key = True
    )

    requisito = models.ForeignKey(
        Requisito,
        on_delete = models.RESTRICT,
        db_constraint = True,                   
        null = False,
        related_name = 'avaliacoes'
    )
    unidade =   models.CharField(
        verbose_name = "Unidade",
        max_length = 50,        
        blank = True
    )
    ano =   models.IntegerField(
        verbose_name = "Ano",                            
        null = False,
        blank = False
    )
    alinea = models.CharField(
        verbose_name = "Alínea",
        blank = True
    )
    pontuacao_maxima =  models.DecimalField(
        verbose_name = "Pontuação Máxima",
        max_digits = 6,
        decimal_places = 2,
        null = True,
        blank = True
    )
    pontuacao_obtida =  models.DecimalField(
        verbose_name = "Pontuação Obtida",
        max_digits = 6,
        decimal_places = 2,
        null = True,
        blank = True
    )
    detalhes = models.TextField(
        verbose_name = "Detalhes",
        blank = True
    )
    periodo_referencia = models.TextField(
        verbose_name = "Período de Referência",
        blank = True
    )
    observacoes = models.TextField(
        verbose_name = "Observações",
        blank = True
    )
    comprovacoes = models.TextField(
        verbose_name = "Comprovações",
        blank = True
    )
    justificativa_cnj = models.TextField(
        verbose_name = "Justificativas - CNJ",
        null=True,
        blank=True
    )
    data_criacao = models.DateTimeField(
        verbose_name = "Data da Criação",
        auto_now_add =True,
        
    )

    class Meta:
        db_table = 'avaliacao_requisito'
        verbose_name = 'Avaliação de Requisito'
        verbose_name_plural = 'Avaliações de Requisitos'
        constraints = [
            models.UniqueConstraint(
                    fields = ['requisito', 'ano'], 
                    name = 'unique_avaliacao_por_ano'
            )
        ]
    def __str__(self):
        return f"Avaliação {self.id_avaliacao} - {self.requisito}"


# ──────────────────────────────────────────────────────────────────
# Tabela - Avaliacao_Unidade
# ──────────────────────────────────────────────────────────────────
class AvaliacaoUnidade(models.Model):
    id_avaliacao_unidade = models.AutoField(
        primary_key = True
    )
    avaliacao = models.ForeignKey(
        AvaliacaoRequisito,
        on_delete = models.RESTRICT,
        db_constraint = True,                   
        null = False,
        related_name = 'unidades'
    )
    expectativa_pontuacao = models.DecimalField(
        verbose_name = 'Expectativa de Pontuação',
        max_digits = 6,
        decimal_places = 2,
        null=True,                              
        blank = True
    )
    observacao_unidade = models.TextField(
        verbose_name = "Observações da unidade",
        blank = True,
    )
    data_envio = models.DateTimeField(                   
        auto_now_add = True,
        blank = True
    )

    class Meta:
        db_table = 'avaliacao_requisito_unidade'

    def __str__(self):
        return f"Avaliação Unidade{ self.id_avaliacao_unidade }"    


# ──────────────────────────────────────────────────────────────────
# Tabela - Avaliacao_Unidade_Anexo
# ──────────────────────────────────────────────────────────────────
def caminho_upload_anexo(instance, filename):
    # 'instance' é o objeto AvaliacaoAnexo que está sendo salvo
    # Isso criará uma estrutura de pastas como: media/anexos/unidade_1/meu_arquivo.pdf
    return f'anexos/unidade_{instance.avaliacao_unidade.id_avaliacao_unidade}/{filename}'

class AvaliacaoUnidadeAnexo(models.Model):
    id_avaliacao_anexo = models.AutoField( 
        primary_key = True 
    )
    avaliacao_unidade = models.ForeignKey(
        AvaliacaoUnidade,
        on_delete=models.RESTRICT,
        related_name = 'anexos'
    )
    nome_arquivo =  models.CharField(
        verbose_name = "Nome do Arquivo",
        max_length = 100,
    )
    tipo_arquivo =  models.CharField(
        verbose_name = "Tipo de Arquivo",
        max_length = 100,
        help_text="Ex: .pdf, .jpg",
        blank = True
    )
    arquivo = models.FileField(
        upload_to = caminho_upload_anexo
    )
    data_upload = models.DateField(
        auto_now_add = True,
    )

    class Meta:
        db_table = 'avaliacaoanexo'

    def __str__(self):
        return f"{self.nome_arquivo} ({self.tipo_arquivo})"

    def save(self, *args, **kwargs ):
        if not self.tipo_arquivo and self.arquivo:
            self.tipo_arquivo = os.path.splitext(self.arquivo.name)[1].lower()
        super().save( *args, **kwargs )

