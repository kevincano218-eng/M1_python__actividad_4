print ("------Bienvenido a la Facturacion------\n")
cant =[]
vnormal = 0.05
vpremium = 0.10

while True:
        bill = int(input("Ingresa la cantidad de facturas: "))
        for i in range(bill):
                value = int(input(f"\nDigite el valor de la factura del cliente #{i + 1}: \n"))
                type = input(f"Digite el tipo de la factura del cliente #{i + 1} (normal/premium): \n").lower()

                if type not in ("normal", "premium"):
                    print("\nTipo de factura invalido, digite nuevamente")
                    continue

                if type == "normal":
                    discount = value * vnormal
                    vtotal = value - discount   
                elif type == "premium":
                    discount = value * vpremium
                    vtotal = value - discount
                
                facture = {
                    'factura' : i + 1,
                    'total' : vtotal,
                }
                cant.append(facture)
        for k in (cant):
            print ("\n-----RESULTADOS-----\n")
            print(f"Total de la factura {k['factura']}: {k['total']} ")
        while True:
            question = input("\n¿Quieres hacer otro calculo?: ").lower()
            if question == "si":
                cant.clear()
                break
            elif question == "no":
                exit()
            else:
                print ("\n¡Digite una opcion valida!")
