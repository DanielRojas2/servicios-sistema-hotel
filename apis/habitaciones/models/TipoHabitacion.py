from django.db import models

class TipoHabitacion(models.Model):
    NRO_CHOICES = (
        ('1','1'),
        ('2','2'),
        ('3','3'),
        ('4','4'),
        ('5','5')
    )
    tipo_habitacion = models.CharField(max_length=50, unique=True)
    nro_camas = models.CharField(max_length=1)

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Tipo Habitación'
        verbose_name_plural = 'Tipo Habitaciones'

    def __str__(self):
        return f"Tipo: {self.tipo_habitacion} - Camas: {self.nro_camas}"
