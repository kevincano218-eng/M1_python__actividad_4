print ("-----Bienvenido a DataMarket--------")
product =  [ ]

while True:
        que_pro = int (input("\nCuantos productos deseas ingresar?: \n"))

        for i in range (que_pro):
            name = input("Digite el nombre del producto: \n")
            print("¡Nombre registrado!\n")
            while True:
                try:
                    price = float(input("Digita el precio del producto: \n$"))
                    print("¡Precio registrado!")
                    break
                except ValueError:
                    print("Error: debes ingresar un número válido para el precio.")

            caducade = input("¿El producto está vencido?")
            products = {
                'nombre' : name,
                'precio' : price,
                'vencido' : caducade
            }

            if caducade == "no":
                product.append(products)
                print("Producto agregado correctamente (NO vencido).")
            else:
                print("Producto vencido — no será agregado al inventario.")

        if len(product) > 0:
            total = sum(item['precio'] for item in product if item['vencido'] == "no")

            print("\n----- RESUMEN -----")
            print("Productos válidos en inventario:")
            for i, item in enumerate(product, start=1):
                if item['vencido'] == "no":
                    print(f"{i}. {item['nombre']} - ${item['precio']}")

            print(f"\nCosto total de productos NO vencidos: ${total}")
        else:
            print("\nNo se agregaron productos válidos al inventario.")
        while True:
            question = input("\n¿Quieres hacer otro calculo? (si/no): ").lower()
            if question == "si":
                product.clear()
                break
            elif question == "no":
                exit()
            else:
                print ("\n¡Digite una opcion valida!")