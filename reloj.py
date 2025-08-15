class Reloj:
    def __init__(self, hora, minutos, segundos):
        self._hora = hora
        self._minutos = minutos
        self._segundos = segundos

    def __str__(self):
        return f"{self._hora:02}:{self._minutos:02}:{self._segundos:02}"

    def adelantar_minuto(self):
        self._minutos += 1
        if self._minutos >= 60:
            self._minutos = 0
            self._hora = (self._hora + 1) % 24

    def actualizar_hora(self, nueva_hora, nuevos_minutos, nuevos_segundos):
        self._hora = nueva_hora
        self._minutos = nuevos_minutos
        self._segundos = nuevos_segundos

    def es_igual(self, otro_reloj):
        return (self._hora == otro_reloj._hora and
                self._minutos == otro_reloj._minutos and
                self._segundos == otro_reloj._segundos)