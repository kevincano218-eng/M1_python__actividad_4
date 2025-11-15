print ("------Bienvenido a la Logistica------\n")

cant = []

count_normal = 0
count_express = 0
count_urgente = 0
while True:
    try:
        package = int(input("Ingresa la cantidad de paquetes: "))
        if package < 1:
            print("¡ERROR! DIgita valores validos")
        else:
            for i in range(package):
                print(f"\nPaquete #{i + 1}\n")
                type = input("\nEscoge el tipo (normal/express/urgente): ").lower()

                if type == "normal":
                    count_normal += 1
                    print ("¡Paquete registrado")
                elif type == "express":
                    count_express += 1
                    print ("Paquete registrado")
                elif type == "urgente":
                    count_urgente += 1
                    print ("Paquete registrado")
                

                types = {
                    'tipo' : type,
                    'cantidad' : i + 1
                    }
                cant.append(types)
            print ("\n-----RESULTADOS-----\n")
            for n in (cant):
                print(f"El paquete {n['cantidad']} es de tipo: {n['tipo']}")
            print("\n----- RESUMEN FINAL -----")
            print(f"Total paquetes normales: {count_normal}")
            print(f"Total paquetes express: {count_express}")
            print(f"Total paquetes urgentes: {count_urgente}")
    except ValueError:
        print("¡ERROR! DIgita valores validos")
    while True:
            question = input("\n¿Quieres hacer otro calculo? (si/no): ").lower()
            if question == "si":
                cant.clear()
                break
            elif question == "no":
                exit()
            else:
                print ("\n¡Digite una opcion valida!")