from django.db import models
from .Hotel import Hotel
from .Piso import Piso

class PisoHotel(models.Model):
    id_hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    id_piso = models.ForeignKey(Piso, on_delete=models.CASCADE)

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Piso Hotel'
        verbose_name_plural = 'Pisos Hotel'
        constraints = [
            models.UniqueConstraint(
                fields=['id_hotel', 'id_piso'],
                name='unique_piso_hotel_constraint'
            )
        ]

    def __str__(self):
        return f"Nro. Piso: {self.nro_piso}"
