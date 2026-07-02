import sys , os , random , subprocess

ruta_del_archivo = "tickets.txt"

def limpiar_pantalla():
    comando = "cls" if os.name == "nt" else "clear"
    subprocess.run([comando], shell=True)

def crear_archivo():
    if not os.path.isfile(ruta_del_archivo):
        archivo = open(ruta_del_archivo, "w", encoding="utf-8")
        archivo.close()

def ticket_existe(numero):
    with open(ruta_del_archivo, "r", encoding="utf-8") as archivo:

        for linea in archivo:

            datos = linea.strip().split(";")

            if datos[0] == str(numero):
                return True

    return False

def generar_numero_ticket():

    while True:
        numero = random.randrange(1000, 9999)
        if not ticket_existe(numero):
            return numero

def alta_ticket():

    while True:
        limpiar_pantalla()

        print("///// ALTA DEL TICKET /////")

        nombre = input("Nombre: ")
        sector = input("Sector: ")
        asunto = input("Asunto: ")
        problema = input("Problema: ")

        numero_ticket = generar_numero_ticket()

        with open(ruta_del_archivo, "a", encoding="utf-8") as archivo:

            archivo.write(
                f"{numero_ticket};{nombre};{sector};{asunto};{problema}\n"
            )

        print("\n||||| TICKET GENERADO |||||")
        print(f"Numero de Ticket: {numero_ticket}")
        print(f"Nombre: {nombre}")
        print(f"Sector: {sector}")
        print(f"Asunto: {asunto}")
        print(f"Problema: {problema}")

        print("\nRecuerde guardar el numero de ticket.")

        opcion = input(
            "\n¿Desea generar otro ticket? (S/N): ").upper()

        if opcion != "S":
            break

def leer_ticket():

    while True:
        limpiar_pantalla()

        print("***** CONSULTA DE TICKET *****")

        numero_buscado = input("Ingrese numero de ticket: ")

        encontrado = False

        with open(ruta_del_archivo, "r", encoding="utf-8") as archivo:

            for linea in archivo:

                datos = linea.strip().split(";")

                if datos[0] == numero_buscado:

                    encontrado = True

                    print("\n ||||| TICKET ENCONTRADO |||||")
                    print(f"Numero: {datos[0]}")
                    print(f"Nombre: {datos[1]}")
                    print(f"Sector: {datos[2]}")
                    print(f"Asunto: {datos[3]}")
                    print(f"Problema: {datos[4]}")
                    break

        if not encontrado:
            print("\nTicket inexistente.")

        opcion = input(
            "\n¿Desea consultar otro ticket? (S/N): ").upper()

        if opcion != "S":
            break

def menu():

    while True:

        limpiar_pantalla()

        print("<<<<< SISTEMA DE TICKETS >>>>>")
        print("1 - Alta Ticket")
        print("2 - Leer Ticket")
        print("3 - Salir")

        opcion = input("\nSeleccione una opcion: ")

        if opcion == "1":

            alta_ticket()

        elif opcion == "2":

            leer_ticket()

        elif opcion == "3":

            confirmar = input(
                "\n¿Confirma que desea salir? (S/N): "
            ).upper()

            if confirmar == "S":

                print("\nPrograma finalizado.")
                sys.exit()

        else:

            print("\nOpción inválida.")
            input("Presione ENTER para continuar...")


crear_archivo()
menu()