libro = 25000

estudiante = input("¿Eres estudiante? (si/no): ").lower()

if estudiante == "si":
    # Descuento de estudiante: 15%
    precio_con_descuento = libro * 0.85
    
    cupon = input("¿Tienes cupón? (escribe el código o deja vacío): ").upper()

    if cupon == "LIBRO10":
        # Descuento adicional del 10% sobre el valor ya descontado
        precio_con_descuento *= 0.90
        print(f"Precio final: ${precio_con_descuento:}")
        print("Se aplicó 15% por estudiante y 10% por cupón.")
    else:
        print(f"Precio final: ${precio_con_descuento:}")
        print("Se aplicó 15% por estudiante. Cupón no válido o no ingresado.")

else:
    print(f"No eres estudiante. Precio final: ${libro:}")
