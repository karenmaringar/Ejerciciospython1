"""Pedir la edad del cliente:
Edad	Precio
< 5 años	Entrada gratis
5 a 11	$5.000
12 a 59	$8.000
≥ 60	$4.000 (descuento adulto mayor)
Mostrar el precio.
Si la edad es negativa, mostrar error."""

edad=int(input("cual es tu edad?"))
descuento=(8000-4000)

if edad <=0:
    print("edad invalida")
elif edad >0 and edad<5:
    print("su entrada es gratis")
elif edad >4 and edad<12:
    print("el precio de su boleta es: 5000")
elif edad >11 and edad<60:
    print(f"el precio de su boleta es: 8000")
else:
    edad >=60
    print (f"tienes un descuento de 4000 el precio de su boleta es:{descuento}")
