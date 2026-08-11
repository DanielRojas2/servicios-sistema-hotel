from django.db import models

class Precio(models.Model):
    cant_personas = models.PositiveSmallIntegerField(default=1)
    factura = models.BooleanField(default=False)
    desayuno = models.BooleanField(default=False)
    precio = models.PositiveSmallIntegerField(default=100)

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Precio'
        verbose_name_plural = 'Precios'

    def __str__(self):
        return f"Cant. Pers: {self.cant_personas} Factura: {self.factura} Desayuno: {self.desayuno} - Precio: {self.precio}"
