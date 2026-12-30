from django.contrib import admin

from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False  # Cadastro pela API, que aplica o hash.

    list_display = ('id', 'nome', 'email', 'tipo', 'data_criacao')
    search_fields = ('nome', 'email')
    list_filter = ('tipo',)
