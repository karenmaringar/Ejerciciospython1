"""Menú: $12.000

Opciones bebida:

sí → $3.000
no → $0
Luego aplicar IVA del 8% al total final.
Mostrar valor con IVA incluido."""
menu=12000
bebida=3000
pedido=(input("compraras el menu? si/no"))
iva= 0.08
preciototal=menu+bebida+(menu + bebida*iva)
preciomenu= menu+(menu*iva)


if pedido == "si":
    print(f"el precio es: {preciomenu}")
    
    bebidasi=(input("quieres bebida? si/no"))
    if bebidasi=="si":
        print(f"el precio de su menu + bebida + IVA es:{preciototal}")
    else:
        bebidasi=="no"
        print(f"el precio de su menu + IVA es:{preciomenu}")
        
elif pedido =="no":
    print("gracias por visitarnos")
else:
    ("escribe si/no como respuesta")


