from django.db import models
from bases.models import ClaseModelo

# Create your models here.
class Categoria(ClaseModelo):
    descripcion = models.CharField(
        max_length=100, 
        unique=True, 
        help_text="Descripción de la categoría"
    )

    def __str__(self):
        return self.descripcion
    
    def save(self):
        self.descripcion = self.descripcion.upper()
        super(Categoria, self).save()

    class Meta:
        verbose_name_plural = "Categorías"

class SubCategoria(ClaseModelo):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    descripcion = models.CharField(
        max_length=100, 
        unique=True, 
        help_text="Descripción de la subcategoría"
    )

    def __str__(self):
        return f'{self.categoria.descripcion} - {self.descripcion}'
    
    def save(self):
        self.descripcion = self.descripcion.upper()
        super(SubCategoria, self).save()

    class Meta:
        verbose_name_plural = "Sub Categorías"
        unique_together = ('categoria', 'descripcion')


class Marca(ClaseModelo):
    descripcion = models.CharField(
        max_length=100, 
        unique=True, 
        help_text="Descripción de la marca"
    )

    def __str__(self):
        return self.descripcion
    
    def save(self):
        self.descripcion = self.descripcion.upper()
        super(Marca, self).save()

    class Meta:
        verbose_name_plural = "Marcas"

class UnidadMedida(ClaseModelo):
    descripcion = models.CharField(
        max_length=100, 
        unique=True, 
        help_text="Descripción de la unidad de medida"
    )

    def __str__(self):
        return self.descripcion
    
    def save(self):
        self.descripcion = self.descripcion.upper()
        super(UnidadMedida, self).save()

    class Meta:
        verbose_name_plural = "Unidades de Medida"

class Producto(ClaseModelo):
    codigo = models.CharField(
        max_length=20, 
        unique=True, 
        help_text="Código del producto"
    )
    codigo_barra = models.CharField(
        max_length=50, 
        unique=True, 
        help_text="Código de barras del producto"
    )
    descripcion = models.CharField(
        max_length=200, 
        help_text="Descripción del producto"
    )
    precio = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        help_text="Precio del producto", 
        default=0.00
    )
    existencia = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        help_text="Cantidad en existencia del producto", 
        default=0.00
    )
    ultima_compra = models.DateField(
        null=True, 
        blank=True, 
        help_text="Fecha de la última compra del producto"
    )
    
    subcategoria = models.ForeignKey(SubCategoria, on_delete=models.CASCADE)
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE)
    unidad_medida = models.ForeignKey(UnidadMedida, on_delete=models.CASCADE)

    def __str__(self):
        return self.descripcion
    
    def save(self):
        self.descripcion = self.descripcion.upper()
        super(Producto, self).save()

    class Meta:
        verbose_name_plural = "Productos"
        unique_together = ('codigo', 'codigo_barra')
    

