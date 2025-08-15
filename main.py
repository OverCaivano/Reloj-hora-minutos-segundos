from reloj import Reloj

reloj1 = Reloj(10, 30, 45)
reloj2 = Reloj(14, 5, 15)
reloj3 = Reloj(10, 30, 45)

print("Reloj 1:", reloj1)
print("Reloj 2:", reloj2)
print("Reloj 3:", reloj3)

reloj1.adelantar_minuto()
print("\nReloj 1 después de adelantar un minuto:", reloj1)

reloj2.actualizar_hora(20, 45, 0)
print("Reloj 2 después de modificar la hora:", reloj2)

print("\n¿Reloj 1 es igual a Reloj 3?", reloj1.es_igual(reloj3))