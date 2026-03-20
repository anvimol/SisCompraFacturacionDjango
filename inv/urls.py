from django.urls import path
from .views import CategoriaDel, CategoriaEdit, CategoriaNew, CategoriasView, MarcasEdit, \
    MarcasInactiva, MarcasNew, MarcasView, ProductoEdit, ProductoNew, ProductosView, SubCategoriaDel, SubCategoriaEdit, \
        SubCategoriaNew, SubCategoriasView, UMEdit, UMEdit, UMInactiva, UMNew, UMView, productoInactiva   

urlpatterns = [
    path('categorias/', CategoriasView.as_view(), name='categorias_list'),
    path('categorias/new/', CategoriaNew.as_view(), name='categoria_new'),
    path('categorias/edit/<int:pk>/', CategoriaEdit.as_view(), name='categoria_edit'),
    path('categorias/del/<int:pk>/', CategoriaDel.as_view(), name='categoria_del'),

    path('subcategorias/', SubCategoriasView.as_view(), name='subcategorias_list'),
    path('subcategorias/new/', SubCategoriaNew.as_view(), name='subcategoria_new'),
    path('subcategorias/edit/<int:pk>/', SubCategoriaEdit.as_view(), name='subcategoria_edit'),
    path('subcategorias/del/<int:pk>/', SubCategoriaDel.as_view(), name='subcategoria_del'),

    path('marcas/', MarcasView.as_view(), name='marcas_list'),
    path('marcas/new/', MarcasNew.as_view(), name='marcas_new'),  
    path('marcas/edit/<int:pk>/', MarcasEdit.as_view(), name='marcas_edit'),
    path('marcas/inactiva/<int:id>/', MarcasInactiva, name='marcas_inactiva'),

    path('unidadmedida/', UMView.as_view(), name='um_list'),
    path('unidadmedida/new/', UMNew.as_view(), name='um_new'),
    path('unidadmedida/edit/<int:pk>/', UMEdit.as_view(), name='um_edit'),
    path('unidadmedida/inactiva/<int:id>/', UMInactiva, name='um_inactiva'),

    path('productos/', ProductosView.as_view(), name='productos_list'),
    path('productos/new/', ProductoNew.as_view(), name='productos_new'),  
    path('productos/edit/<int:pk>/', ProductoEdit.as_view(), name='productos_edit'),
    path('productos/inactiva/<int:id>/', productoInactiva, name='productos_inactiva'),
]
    