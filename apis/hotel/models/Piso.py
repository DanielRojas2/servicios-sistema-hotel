from django.db import models

class Piso(models.Model):
    nro_piso = models.PositiveSmallIntegerField(default=1)

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Piso'
        verbose_name_plural = 'Pisos'

    def __str__(self):
        return f"Nro. Piso: {self.nro_piso}"
