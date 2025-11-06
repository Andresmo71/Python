salir=False


while salir==False:
    numero=input("Dime una opcion para el menu")
    match numero:
        case "2":
            print("El numero es el 2")
        case "3":
            print("El numero es el 3")
        case "4" | "5":
            print("El numero es el 4 o el 5")
        case "x" | "6":
            print("Salir")
            salir=True
        case _:
            print("No es ninguna opcion")
