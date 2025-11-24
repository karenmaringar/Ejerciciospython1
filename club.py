"""Pedir edad y documento.

Reglas:

Edad ≥ 18 → puede entrar solo si tiene documento.
Si la edad < 18 → "Entrada denegada"
Si tiene 18 o más pero no tiene documento → "Debe presentar documento
 <=   >= """

while True:
    edad = int(input("Ingresa tu edad: "))
    
    if edad < 18:
        print("Entrada denegada. ")
        break   # Detiene todo el programa
    
    documento = input("¿Tienes documento? (si/no): ").strip().lower()

    if documento == "si":
        print("Puedes entrar")
    else:
        print("Debe presentar documento")
           