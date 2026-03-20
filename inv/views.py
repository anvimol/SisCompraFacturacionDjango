from urllib import request
from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.decorators import login_required, permission_required  
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views import generic
from django.contrib import messages
from .models import Categoria, Producto, SubCategoria, Marca, UnidadMedida
from .forms import CategoriaForm, MarcasForm, ProductoForm, SubCategoriaForm, UnidadMedidaForm

from bases.views import SinPrivilegios

# Create your views here.
class CategoriasView(SinPrivilegios, generic.ListView):
    model = Categoria
    template_name = 'inv/categorias_list.html'
    context_object_name = 'obj'
    permission_required = "inv.view_categoria"

class CategoriaNew(SuccessMessageMixin, SinPrivilegios, generic.CreateView):
    permission_required="inv.add_categoria"
    model = Categoria
    template_name = 'inv/categorias_form.html'
    context_object_name = 'obj'
    form_class = CategoriaForm
    success_url = reverse_lazy('inv:categorias_list')   
    login_url = 'bases:login'
    success_message = 'Categoria creada correctamente'

    def form_valid(self, form):
        form.instance.uc = self.request.user
        return super().form_valid(form)
    
class CategoriaEdit(SuccessMessageMixin, SinPrivilegios, generic.UpdateView):
    permission_required="inv.change_categoria"
    model=Categoria
    template_name="inv/categorias_form.html"
    context_object_name = "obj"
    form_class=CategoriaForm
    success_url=reverse_lazy("inv:categorias_list")
    success_message="Categoria Actualizada Satisfactoriamente"

    def form_valid(self, form):
        form.instance.um = self.request.user.id
        return super().form_valid(form)
    
class CategoriaDel(SuccessMessageMixin,SinPrivilegios, generic.DeleteView):
    permission_required="inv.delete_categoria"
    model=Categoria
    template_name='inv/catalogos_del.html'
    context_object_name='obj'
    success_url=reverse_lazy("inv:categorias_list")
    success_message="Categoría Eliminada Satisfactoriamente"

class SubCategoriasView(SinPrivilegios, generic.ListView):
    permission_required = "inv.view_subcategoria"
    model = SubCategoria
    template_name = "inv/subcategorias_list.html"
    context_object_name = "obj"

class SubCategoriaNew(SuccessMessageMixin, SinPrivilegios, generic.CreateView):
    model=SubCategoria
    template_name="inv/subcategorias_form.html"
    context_object_name = "obj"
    form_class=SubCategoriaForm
    success_url=reverse_lazy("inv:subcategorias_list")
    success_message="Sub Categoría Creada Satisfactoriamente"
    permission_required="inv.add_subcategoria"

    def form_valid(self, form):
        form.instance.uc = self.request.user
        return super().form_valid(form)
    
class SubCategoriaEdit(LoginRequiredMixin, generic.UpdateView):
    model=SubCategoria
    template_name="inv/subcategorias_form.html"
    context_object_name = "obj"
    form_class=SubCategoriaForm
    success_url=reverse_lazy("inv:subcategorias_list")
    success_message="Sub Categoría Actualizada Satisfactoriamente"
    permission_required="inv.change_subcategoria"

    def form_valid(self, form):
        form.instance.um = self.request.user.id
        return super().form_valid(form)

class SubCategoriaDel(SuccessMessageMixin,SinPrivilegios, generic.DeleteView):
    model=SubCategoria
    template_name='inv/catalogos_del.html'
    context_object_name='obj'
    success_url=reverse_lazy("inv:subcategorias_list")
    success_message="Sub Categoría Eliminada"
    permission_required="inv.delete_subcategoria"

class MarcasView(SinPrivilegios, generic.ListView):
    permission_required = "inv.view_marca"
    model = Marca
    template_name = 'inv/marcas_list.html'
    context_object_name = 'obj'

class MarcasNew(SuccessMessageMixin, SinPrivilegios, generic.CreateView):
    model = Marca
    template_name = 'inv/marcas_form.html'
    context_object_name = 'obj'
    form_class = MarcasForm
    success_url = reverse_lazy('inv:marcas_list')   
    success_message = 'Marca creada correctamente'
    permission_required = "inv.add_marca"

    def form_valid(self, form):
        form.instance.uc = self.request.user
        return super().form_valid(form)
    
class MarcasEdit(SuccessMessageMixin, SinPrivilegios, generic.UpdateView):
    model = Marca
    template_name = 'inv/marcas_form.html'
    context_object_name = 'obj'
    form_class = MarcasForm
    success_url = reverse_lazy('inv:marcas_list')   
    success_message = 'Marca actualizada correctamente'
    permission_required = "inv.change_marca"   

    def form_valid(self, form):
        form.instance.um = self.request.user.id
        return super().form_valid(form)
    
@login_required(login_url='/login/')  
@permission_required('inv.change_marca', login_url='bases:sin_privilegios')
def MarcasInactiva(request, id):
    marca = Marca.objects.filter(pk=id).first()
    context= {}
    template_name = 'inv/catalogos_del.html'

    if not marca:
        return redirect('inv:marcas_list')
    
    if request.method == 'GET':
        context = {'obj': marca}

    if request.method == 'POST':
        marca.estado = False
        marca.save()
        messages.success(request, 'Marca inactivada correctamente.')
        return redirect('inv:marcas_list')
    return render(request, template_name, context)

class UMView(SinPrivilegios, generic.ListView):
    model = UnidadMedida
    template_name = "inv/um_list.html"
    context_object_name = "obj"
    permission_required="inv.view_unidadmedida"


class UMNew(SuccessMessageMixin,SinPrivilegios,
                   generic.CreateView):
    model=UnidadMedida
    template_name="inv/um_form.html"
    context_object_name = 'obj'
    form_class=UnidadMedidaForm
    success_url= reverse_lazy("inv:um_list")
    success_message="Unidad Medida Creada"
    permission_required="inv.add_unidadmedida"

    def form_valid(self, form):
        form.instance.uc = self.request.user
        print(self.request.user.id)
        return super().form_valid(form)


class UMEdit(SuccessMessageMixin,SinPrivilegios,
                   generic.UpdateView):
    model=UnidadMedida
    template_name="inv/um_form.html"
    context_object_name = 'obj'
    form_class=UnidadMedidaForm
    success_url= reverse_lazy("inv:um_list")
    success_message="Unidad Medida Editada"
    permission_required="inv.change_unidadmedida"

    def form_valid(self, form):
        form.instance.um = self.request.user.id
        print(self.request.user.id)
        return super().form_valid(form)

@login_required(login_url="/login/")
@permission_required("inv.change_unidadmedida",login_url="/login/")    
def UMInactiva(request, id):
    um = UnidadMedida.objects.filter(pk=id).first()
    context= {}
    template_name = 'inv/catalogos_del.html'

    if not um:
        return redirect('inv:um_list')
    
    if request.method == 'GET':
        context = {'obj': um}

    if request.method == 'POST':
        um.estado = False
        um.save()
        return redirect('inv:um_list')
    return render(request, template_name, context)

class ProductosView(SinPrivilegios, generic.ListView):
    model = Producto
    template_name = 'inv/productos_list.html'
    context_object_name = 'obj'
    permission_required="inv.view_producto"

class ProductoNew(SuccessMessageMixin, SinPrivilegios, generic.CreateView):
    model=Producto
    template_name="inv/productos_form.html"
    context_object_name = 'obj'
    form_class=ProductoForm
    success_url= reverse_lazy("inv:productos_list")
    success_message="Producto Creado"
    permission_required="inv.add_producto"

    def form_valid(self, form):
        form.instance.uc = self.request.user
        return super().form_valid(form)

class ProductoEdit(SuccessMessageMixin, SinPrivilegios, generic.UpdateView):
    model=Producto
    template_name="inv/productos_form.html"
    context_object_name = 'obj'
    form_class=ProductoForm
    success_url= reverse_lazy("inv:productos_list")
    success_message="Producto Editado"
    permission_required="inv.change_producto"

    def form_valid(self, form):
        form.instance.um = self.request.user.id
        return super().form_valid(form)

@login_required(login_url="/login/")
@permission_required("inv.change_producto",login_url="/login/")    
def productoInactiva(request, id):
    producto = Producto.objects.filter(pk=id).first()
    context= {}
    template_name = 'inv/catalogos_del.html'

    if not producto:
        return redirect('inv:productos_list')
    
    if request.method == 'GET':
        context = {'obj': producto}

    if request.method == 'POST':
        producto.estado = False
        producto.save()
        return redirect('inv:productos_list')
    return render(request, template_name, context)  