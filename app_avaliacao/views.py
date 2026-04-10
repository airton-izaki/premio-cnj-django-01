import pandas as pd

from django.shortcuts                                   import render, redirect, get_object_or_404
from django.urls                                        import reverse
from django.contrib                                     import messages
from app_avaliacao.models                               import Eixo, AvaliacaoUnidadeAnexo, Requisito, AvaliacaoRequisito, AvaliacaoUnidade
from app_avaliacao.forms.criar_requisito                import RequisitoForm
from app_avaliacao.forms.criar_avaliacao_requisito_form import FormAvaliacaoRequisito



def Dashboard(request):
    return render(request, 'app_avaliacao/dashboard.html')

# ────────────────────────────────────────────────────────────────────────
# Listar Requisito
# ────────────────────────────────────────────────────────────────────────
def Listar_Requisito(request):

    eixos = Eixo.objects.all().order_by('nome')    

    requisitos = (
        Requisito.objects
        .select_related('eixo')
        .order_by('id_requisito', 'eixo', 'nome_requisito')
    )

    dados = []
    for r in requisitos:
        dados.append({
            "ID": r.id_requisito,
            "Eixo": r.eixo.nome,
            "Requisito": r.nome_requisito,
            "Status": r.status if r.status else "-",
            "Ações": f'<a href = "{reverse("requisito_editar", args = [r.id_requisito])}" >✏️</a>',
        })
    df = pd.DataFrame(dados)
    total = len(df)
    tabela_html = df.to_html(
        classes = 'table table-sm table-striped table-hover align-middle mb-0',
        index = False,
        border = 0,
        justify = 'left',
        escape = False
    )
    form = RequisitoForm()
    return render(request, 'app_avaliacao/requisito.html', {        
        'tabela':  tabela_html,
        'form':    form,
        'total':   total,
        'eixos':   eixos,       
    })

# ────────────────────────────────────────────────────────────────────────
# Listar Avaliação
# ────────────────────────────────────────────────────────────────────────
def Listar_Avaliacao(request):     

    eixos = Eixo.objects.all().order_by('nome')

    avaliacao = (
        AvaliacaoRequisito.objects
        .select_related('requisito')
        .order_by('id_avaliacao')
    )

    avaliacao = (
        AvaliacaoRequisito.objects
        .select_related('requisito')
        .order_by('id_avaliacao')
    )
    
    id_sel = request.GET.get("id")
    avaliacao_selecionada = None
    dados_unidade = None

    if id_sel:
        avaliacao_selecionada = get_object_or_404(
            AvaliacaoRequisito,
            pk = id_sel
        )
        dados_unidade = AvaliacaoUnidade.objects.filter(
            avaliacao = avaliacao_selecionada
        ).first()

    dados = []

    for r in avaliacao:
        url_editar = reverse('editar_avaliacao', kwargs={'pk': r.id_avaliacao})
        url_detalhe = reverse('listar_avaliacao') + f'?id={r.id_avaliacao}'
        
        
        dados.append({            
            "id":               r.id_avaliacao,
            "Requisito":        r.requisito.nome_requisito if r.requisito else "-",
            "Ano":              r.ano,
            "Unidade":          r.unidade,            
            "Pontuação Máxima": r.pontuacao_maxima,
            "Pontuação Obtida": r.pontuacao_obtida if hasattr(r, 'pontuacao_obtida') else "-",         
            "Ações":(
                f'<a href="{url_detalhe}" class="btn btn-info btn-sm title="Detalhes">👁️</a> '
                f'<a href="{url_editar}" class="btn"  class = "btn title="Editar">✏️</a>'
                ), 
        })

    df = pd.DataFrame(dados)  
    df = df.replace({None: ''})
    tabela_html = df.to_html(
        classes = 'table table-sm table-striped table-hover align-middle mb-0',
        index = False,
        border = 0,
        escape = False,
        na_rep = '',
        justify = 'left'
    )
  
    return render(request, 'app_avaliacao/avaliacao.html', {        
        'tabela': tabela_html,        
        'total': len(df),
        'eixos': eixos,
        'form': FormAvaliacaoRequisito(),
        'avaliacao_selecionada': avaliacao_selecionada,
        'dados_unidade': dados_unidade,
    })


# ────────────────────────────────────────────────────────────────────────
# Requisito - Form
# ────────────────────────────────────────────────────────────────────────
def Requisito_Form(request, pk = None):
    instance = get_object_or_404(Requisito, pk=pk) if pk else None
    
    form = RequisitoForm(request.POST or None, instance = instance)

    if request.method == 'POST' and form.is_valid():
        form.save()

        msg = "atualizado" if pk else "cadastrado"
        messages.success(request, f'Requisito salvo com sucesso!')

        return redirect('requisito')
    
    context = {
        'form': form,
        'titulo': 'Editar Requisito' if pk else 'Cadastrar um novo requisito',
        'acao': 'Salvar alterações' if pk else 'Cadastrar',
        'eixos': Eixo.objects.all().order_by('nome'),
    }

    return render(request, 'app_avaliacao/criar_requisito.html', context)

# ────────────────────────────────────────────────────────────────────────
# Avaliacao - Form
# ────────────────────────────────────────────────────────────────────────
def Avaliacao_Requisito_Form(request, pk = None):
    instance = get_object_or_404(AvaliacaoRequisito, pk = pk) if pk else None    
    
    form = FormAvaliacaoRequisito(request.POST or None, instance = instance)
    
    if request.method == 'POST':
        if form.is_valid():
            avaliacao = form.save()
            txt = "atualizada" if pk else "cadastrada"        
            messages.success(request, f'Avaliação "{avaliacao}" {txt} com sucesso!')

            return redirect('listar_avaliacao')
        
        else:
            messages.error(request, "Erro ao salvar. Verifique os campos abaixo.")
            print(form.errors)

    context = {
        'form': form,
        'modo_edicao': pk is not None,
        'titulo': 'Editar Avaliação de Requisito' if pk else 'Cadastrar nova Avaliação de Requisito',
        'acao': 'Salvar alterações' if pk else 'Cadastrar',        
    }

    return render(request, 'app_avaliacao/avaliacao_requisito.html', context)

# ──────────────────────────────────────────────────────────────────────────
# Avaliação - Unidade
# ──────────────────────────────────────────────────────────────────────────
def AvaliacaoUnidadeForm(request, avaliacao_id):
    avaliacao_requisito = get_object_or_404(AvaliacaoRequisito, pk = avaliacao_id)

    avaliacao_unidade = AvaliacaoUnidade.objects.filter(avaliacao = avaliacao_requisito).first()

    if request.method == "POST":
        expectativa = request.POST.get('expectativa_pontuacao')
        obs = request.POST.get('observacao_unidade')

        obj_unidade, _ = AvaliacaoUnidade.objects.update_or_create(
            avaliacao = avaliacao_requisito,
            defaults = {
                'expectativa_pontuacao':    expectativa,
                'observacao_unidade':   obs,
            }
        )

        arquivos = request.FILES.getlist('arquivos_anexos')
        for f in arquivos:
            AvaliacaoUnidadeAnexo.objects.create(
                avaliacao_unidade = obj_unidade,
                arquivo = f,
                nome_arquivo = f.name  # O save() do model cuidará do tipo_arquivo
            )

        messages.success(request, "Avaliação da unidade registrada com sucesso!")
        return redirect('listar_avaliacao')

    return render(request, 'app_avaliacao/avaliacao_unidade.html', {
        'avaliacao_requisito': avaliacao_requisito,
        'avaliacao_unidade': avaliacao_unidade
    })


# ───────────────────────────────────────────────────────────────────
# Anexos
# ───────────────────────────────────────────────────────────────────

