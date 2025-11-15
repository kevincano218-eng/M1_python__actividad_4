print ("----ESCUELA----\n")
cant =[]
while True:
    students = int(input("¿Cuantos estudiantes vas a ingresar?: "))
    for i in range(students):
        while True:
            print (f"\nESTUDIANTE {i + 1}:\n")
            try:
                note1 = float(input(f"\nDigite la primer nota del estudiante {i + 1}: "))
                note2 = float(input(f"\nDigite la segunda nota del estudiante {i + 1}: "))
                note3 = float(input(f"\nDigite la tercer nota del estudiante {i + 1}: "))
                break
            except ValueError:
                print ("\n¡ERROR! digita valores validos.")

        promedio = (note1 + note2 + note3) / 3

        if promedio < 3.0:
            rest = "REPROBADO"
        elif promedio >= 3.0:
            rest = "APROBADO"

        list = {
            'estudiante' : i + 1,
            'promedio' : round(promedio, 1),
            'mensaje' : rest
        }

        cant.append(list)
    print("\n----RESULTADOS----")
    for final in cant:
        print(f"Estudiante {final['estudiante']}: Promedio = {final['promedio']} {final['mensaje']}")
    while True:
                question = input("\n¿Quieres hacer otro calculo?: ").lower()
                if question == "si":
                    cant.clear()
                    break
                elif question == "no":
                    exit()
                else:
                    print ("\n¡Digite una opcion valida!")    


