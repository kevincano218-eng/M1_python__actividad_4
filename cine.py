print ("-----Cine-----\n")
movie = []

while True:
    ques_mo = int (input("Cuantas peliculas hay?: \n"))
    corta = 0
    media = 0
    larga = 0
    for i in range (ques_mo):
        while True:
            try: 
                dur = int (input (f"Digite la duracion de la pelicula #{i + 1}: \n"))
                break
            except ValueError:
                print ("¡ERROR! Digite un valor valido...")

        if dur < 100:
            clasif = "Corta"
            corta += 1
        elif 100 <= dur <= 150:
            clasif = "Media"
            media += 1
        else:
            clasif = "Larga"
            larga += 1

        movies = {
            'pelicula' : i + 1,
            'duracion' : dur,
            'clasificacion' : clasif
        }
        movie.append(movies)

    print("\n----- Lista de películas -----\n")
    for item in (movie):
        print(f"Pelicula #{item['pelicula']}. {item['duracion']} minutos - Clasificación: {item['clasificacion']}")
    print("\n----- Cantidad de películas por clasificación -----\n")
    print(f"Cortas: {corta}")
    print(f"Medias: {media}")
    print(f"Largas: {larga}")
    print(f"Total de películas digitadas: {len(movie)}")
    while True:
                question = input("\n¿Quieres hacer otro calculo?: ").lower()
                if question == "si":
                    movie.clear()
                    break
                elif question == "no":
                    exit()
                else:
                    print ("\n¡Digite una opcion valida!") 


