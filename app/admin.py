from django.contrib import admin
from .models import Categoria, Produto, Venda

admin.site.register(Categoria)

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'categoria', 'preco', 'estoque')
    search_fields = ('nome', 'descricao')
    list_filter = ('categoria',)

@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = ('id', 'produto', 'quantidade', 'valor_total', 'data_venda')
    readonly_fields = ('data_venda',) 