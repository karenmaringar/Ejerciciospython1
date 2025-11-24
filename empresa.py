"""El usuario ingresa dos notas (0.0 - 5.0):

Prueba técnica (70%)
Prueba lógica (30%)
Cálculo: nota_final = (tecnica * 0.7) + (logica * 0.3)

Condiciones:

nota_final ≥ 3 → “Aprobado”
2 ≤ nota_final < 3 → “Revisión”
< 2 → “Reprobado”
Validar que las notas estén en rango."""


def pedir_nota(nombre):
    while True:
        try:
            nota = float(input(f"Ingrese la nota de {nombre} (0.0 - 5.0): "))
            if 0.0 <= nota <= 5.0:
                return nota
            else:
                print("Error: La nota debe estar entre 0.0 y 5.0.")
        except ValueError:
            print("Error: Debes ingresar un número válido.")

# Pedir notas
tecnica = pedir_nota("prueba técnica")
logica = pedir_nota("prueba lógica")

# Calcular nota final
nota_final = (tecnica * 0.7) + (logica * 0.3)

# Mostrar resultado
print(f"\nLa nota final es: {nota_final:.2f}")

# Clasificación
if nota_final >= 3:
    print("Estado: Aprobado")
elif 2 <= nota_final < 3:
    print("Estado: Revisión")
else:
    print("Estado: Reprobado")