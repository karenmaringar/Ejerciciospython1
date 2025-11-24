"""Tarifa:

0 a 5 horas: $2.000 x hora
5 horas: $2.000 x hora + multa fija de $5.000

Validar horas:

No permitir números negativos.
Mostrar valor total."""

tarifa=int(input("Cuantas horas estuviste en el parqueadero?"))
preciohora=2000
valormulta=5000
total=tarifa*preciohora
multa= (total + valormulta)
valormulta=5000

if tarifa>0 and tarifa<6:
    print (f"El numero de horas es:{tarifa} debes pagar:{total}")
elif tarifa>5:
    print (f"el  numero de horas es:{tarifa} excediste las 5 horas-debes pagar con multa:{multa}")
else:
   print ("no se permiten numeros negativos")
