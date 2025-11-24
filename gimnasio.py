"""Pedir cuántos días entrenó esta semana.

≥ 4 días → "¡Excelente disciplina!" + gana 1 punto de energía
2 o 3 → "Bien, pero puedes dar más"
0 o 1 → "No aflojes, tú puedes mejorar"
Mostrar mensaje y si aplica, los puntos ganados."""

dias=int(input("cuantos dias entreno esta semana?"))

if dias >=4:
    print("¡Excelente disciplina! gana 1 punto de energía")
elif dias >=2:
    print("Bien, pero puedes dar más")
elif dias == 0 or dias == 1:
    print("No aflojes, tú puedes mejorar")
else:
    print ("no se permiten numeros negativos")