from django.contrib import admin

from .models import Eixo, Requisito, AvaliacaoRequisito

# Registre seus modelos aqui para eles aparecerem no Admin
admin.site.register(Eixo)
admin.site.register(Requisito)
admin.site.register(AvaliacaoRequisito)
