salir=False
while salir==False:
    print("Introduce un numero")
    numero=input("Introduce un numero")

    try:
        if not numero.isdigit():
            raise ValueError ("Error , debe ser un numero")
        if len(numero) !=4:
            raise ValueError ("Error , el numero debe tener 4 cifras")
        if numero.count(numero[0]) ==4:
            raise ValueError ("Error , no pueden ser todos los numeros iguales ")
    except ValueError as e:
        print("❌ Error:", e)
    else:
        numero=int(numero)
def numeroMayoMenor (numero):
    numero=list(numero)

