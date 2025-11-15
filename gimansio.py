print ("--------Bienvenido a gimnasio ProFit---------\n")
weeks = []
points = 0

while True:
    num_weeks = int(input("¿Cuántas semanas deseas ingresar?: "))
    print("¡Semanas ingresadas correctamente!\n")


    for i in range(num_weeks):
        while True:
            days = int(input(f"\nIngrese los días entrenados en la semana {i+1}: "))
            if days < 1 or days > 7:
                print ("\n¡ERROR! Digite entre 1 y 7 semanales.")
            else:
                if days >= 5:
                    day_points = 10
                    points += day_points
                elif days >= 3 and days <= 4:
                    day_points = 5
                    points += day_points   
                elif days <= 2 and days < 3:
                    day_points = 2
                    points += day_points
                weeks.append({'semana' : i + 1,'puntos' : day_points})
                break

    print ("\n--------RESULTADOS------")
    for i in weeks:
        print (i)
    print (f"\ntotal puntos: {points}")
    while True:
                question = input("\n¿Quieres hacer otro calculo? (si/no): ").lower()
                if question == "si":
                    weeks.clear()
                    break
                elif question == "no":
                    exit()
                else:
                    print ("\n¡Digite una opcion valida!")