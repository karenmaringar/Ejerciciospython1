"""La panadería de Don Pancho vende pan a $300 cada uno.

Reglas:

Si compra más de 20 panes → 10% descuento
Si compra más de 50 panes → 20% descuento
Si ingresa una cantidad negativa, mostrar "Cantidad inválida"
Calcular y mostrar el total."""

cantidad=int(input("Cuantos panes quieres comprar?"))
pan=300
total=cantidad*pan 
descuento10=total-(total*0.1)
descuento20=total-(total*0.2)
if cantidad <=0:
    print("la cantidad es invalida")


elif cantidad >0 and cantidad <20: 
     print(f"el total de tu compra es:{total}")
elif cantidad > 19 and cantidad <50:
    print(f"el costo de tu compra es:{total} tienes un descuento del 10% descuento total:{descuento10}")
else:
    cantidad > 50
    print(f"el costo de tu compra es:{total} tienes un descuento del 20% descuento total:{descuento20}")
     
