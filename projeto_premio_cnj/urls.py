"""
URL configuration for projeto_premio_cnj project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib           import admin
from django.urls              import path, include
from django.conf.urls.static  import static
from django.conf              import settings
from app_home.views           import HomePage
from app_avaliacao.views      import Dashboard, Listar_Requisito, Requisito_Form,  Avaliacao_Requisito_Form, Listar_Avaliacao, AvaliacaoUnidadeForm
from app_home.views           import LoginView, LogouView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',                           HomePage,                  name = 'home'),    
    path('avaliacao/',                 Listar_Avaliacao,          name = 'listar_avaliacao'), 
    path('avaliacao/cadastrar/',       Avaliacao_Requisito_Form,  name = 'cadastrar_avaliacao'),
    path('avaliacao/avaliar_unidade/<int:avaliacao_id>/', AvaliacaoUnidadeForm, name = 'cadastrar_avaliacao_unidade'),
    path('avaliacao/editar/<int:pk>/', Avaliacao_Requisito_Form,  name='editar_avaliacao'),
    path('dashboard/',                 Dashboard,           name = 'dashboard'),
    # Listagem
    path('requisito/',                 Listar_Requisito,    name = 'requisito') ,
    # Rota para Editar: captura o ID (pk)
    path('requisito/editar/<int:pk>/', Requisito_Form,      name = 'requisito_editar'),
    # Rota para Cadastrar: não passa pk (o valor padrão na função é None)
    path('requisito/cadastrar/',       Requisito_Form,      name = 'cadastrar_requisito'),
    
    path("login/",                     LoginView,           name = "login"),
    path("logout/",                    LogouView,           name = "logout"),
]


