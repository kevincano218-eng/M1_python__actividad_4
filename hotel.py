print ("------Bienvenido a la Facturacion------\n")

cant = []
nofree = 0
roomate = 0

while True:
    room = int(input("Ingrese la cantidad de habitaciones: "))

    for i in range(room):
        print (f"\nHabitacion # {i + 1}\n")
        room1 = int(input(f"Digite el numero de la habitacion {i + 1}: "))
        busy = input (f"¿La habitacion #{room1} está ocupada (si/no): ").lower()

        if busy == "si":
            free = "Ocupada"
            nofree += 1
        elif busy == "no":
            free = "Libre"
            roomate += 1
        else: 
            print ("¡Digite un valor valido!")
            continue

        listroom = {
            'habitaciones' : room1,
            'estado' : free
        }

        cant.append(listroom)

    print ("\n-----RESULTADOS-----\n")   
    print(f"Habitaciones ocupadas: {nofree}")
    print(f"Habitaciones libres: {roomate}")

    print("\nLista de habitaciones libres:")
    for h in cant:
        if h['estado'] == "Libre":
            print(f" - Habitación #{h['habitaciones']}")

    while True:
        question = input("\n¿Quieres hacer otro calculo? (si/no): ").lower()
        if question == "si":
            cant.clear()
            nofree = 0
            roomate = 0
            break
        elif question == "no":
            exit()
        else:
            print("¡Digite una opcion valida!")

    



