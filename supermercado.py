"""Cada producto cuesta $2.000.

Reglas:

30 unidades → 15% descuento

10 unidades → 5% descuento

Si el total después del descuento es < $50.000 → agregar $5.000 de envío
Calcular total final."""
producto = 2000

# Pedir unidades
unidades =int(input("¿Cuántas unidades vas a comprar?: "))

# Calcular total sin descuento
total = producto * unidades

# Aplicar descuentos
if unidades >= 30:
    total = total * 0.85   # 15% descuento
elif unidades >= 10:
    total = total * 0.95   # 5% descuento

# Agregar envío si el total es menor de 50.000
if total < 50000:
    total += 5000

# Mostrar resultado final
print(f"El total final es: ${total}")




