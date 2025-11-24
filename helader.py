# Precios
precios = {
    "chocolate": 4000,
    "vainilla": 3500
}

# Pedir sabor
sabor = input("Ingrese el sabor (chocolate/vainilla): ").lower()

# Verificar si el sabor existe
if sabor not in precios:
    print("Sabor no disponible")
else:
    total = precios[sabor]

    # Preguntar por topping
    topping = input("¿Desea topping? (sí/no): ").lower()

    if topping == "sí" or topping == "si":
        total += 1000

    # Mostrar total
    print(f"El total a pagar es: ${total}")
