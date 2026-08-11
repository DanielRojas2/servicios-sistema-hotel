from django.db import models
from .TipoHabitacion import TipoHabitacion
from ...hotel.models.PisoHotel import PisoHotel

class Habitacion(models.Model):
    ESTADO_CHOICES = (
        ('disponible', 'Disponible'),
        ('ocupado', 'Ocupado'),
        ('limpieza', 'Limpieza')
    )

    nro_habitacion = models.CharField(max_length=5)
    descripcion = models.CharField(255)
    estado_habitacion = models.CharField(
        max_length=10, choices=ESTADO_CHOICES, default='disponible'
    )
    id_pisohotel = models.ForeignKey(PisoHotel, on_delete=models.CASCADE)
    id_tipohabitacion = models.ForeignKey(TipoHabitacion, on_delete=models.CASCADE)

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
            verbose_name = 'Habitación'
            verbose_name_plural = 'Habitaciones'

    def __str__(self):
            return f"Habitación: {self.nro_habitacion} - Hotel: {self.id_pisohotel.id_hotel.nombre_hotel}"
