print ("------Bienvenido al taller------\n")

cant = []
pricehour = 20000
pricepart = 50000

while True:
        amount = int(input("\nDigita la cantidad de vehiculos: "))
        for i in range(amount): 
            print(f"\n----VEHICULO {i + 1}---- \n")
            hour = int(input(f"\nDigita la cantidad de horas del vehiculo {i + 1}: "))
            part = int(input(f"\nDigita la cantidad de piezas del vehiculo {i + 1}: "))

        if hour >  10:
            message = "Compleja"
        elif part > 4 :
            message = "Compleja"
        else:
            message = "No compleja"

        valuecar1 = pricehour * hour
        valuecar2 = pricepart * part

        total = valuecar1 + valuecar2

        machine = {
            'vehiculo' : i,
            'costo' : total,
            'complejidad' : message
        }
        cant.append(machine)
        
        print ("\n-----RESULTADOS-----\n")
        for n in (cant):
            print(f"Vehiculo {n ['vehiculo'] + 1}: Costo: {n['costo']}. Complejidad: {n['complejidad']}")

        while True:
                question = input("\n¿Quieres hacer otro calculo? (si/no): ").lower()
                if question == "si":
                    cant.clear()
                    break
                elif question == "no":
                    exit()
                else:
                    print ("\n¡Digite una opcion valida!")