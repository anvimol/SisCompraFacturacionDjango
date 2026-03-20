from django.contrib import admin

from .models import Categoria, Marca, Producto, SubCategoria, UnidadMedida

# Register your models here.
admin.site.register(Categoria)
admin.site.register(SubCategoria)
admin.site.register(Marca)
admin.site.register(UnidadMedida)
admin.site.register(Producto)
