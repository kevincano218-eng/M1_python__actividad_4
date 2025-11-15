continuar = "si"
print("-----Empresa-----\n")

while continuar == "si":          
    empleados = {}
    while True:
        try:
            cantidad = int(input("¿Cuántos empleados desea ingresar? \n"))
            if cantidad > 0:
                break
            else:
                print("Debe ingresar un número mayor que 0.")
        except:
            print("Error: ingrese un número válido.")
    for i in range(cantidad):
        nombre = input(f"\nNombre del empleado {i+1}: ")
        ventas = []
        j = 0
        while j < 3:
            try:
                venta = float(input(f"  Ingrese venta {j+1}: "))
                if venta >= 0:
                    ventas.append(venta)
                    j += 1
                else:
                    print("La venta no puede ser negativa.")
            except:
                print("Error: debe ingresar un número válido.")

        empleados[nombre] = ventas

    print("\n--- RESULTADOS ---")
    for nombre in empleados:
        promedio = sum(empleados[nombre]) / 3

        if promedio >= 6:
            calificacion = "Excelente"
        elif promedio >= 3:
            calificacion = "Bien"
        else:
            calificacion = "Bajo rendimiento"

        print(f"{nombre}: {calificacion}")

    continuar = input("\n¿Desea ingresar otra lista completa? (si/no): ").lower()
    while continuar not in ("si", "no"):
        if continuar == "si".lower():
            venta.clear()
        continuar = input("Respuesta inválida. Ingrese 'si' o 'no': ").lower()