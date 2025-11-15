print ("------Bienvenido a la PlayList--------\n")
single = []
while True:
    song = int (input("Digita cuantas canciones deseas ingresar: \n"))
    for i in range (song):
        while True:
            gender = (input(f"Ingrese el genero musical {i+1}: \n")).lower()
            if gender in single:
                print ("El genero ya se encuentra en la lista, no se va a agregar.\n")

            else: 
                single.append(gender) 
                print ("Genero agregado. \n")
                break
                

    print("\n---Resultados---\n")
    print(single)

    while True:
                question = input("\n¿Quieres hacer otro calculo? (si/no): ").lower()
                if question == "si":
                    single.clear()
                    break
                elif question == "no":
                    exit()
                else:
                    print ("\n¡Digite una opcion valida!")



