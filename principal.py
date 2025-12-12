from datos import salas, reservas
from validaciones import validar_sala, validar_hora, validar_hora_disponible
from funciones import registrar_reserva, mostrar_reservas

def menu():
    print("\n=== SISTEMA DE RESRVAS ===")
    print("1. Registro de Reserva")
    print("2. Mostrar Resrvas")
    print("3. Salir")
    return input("Ingrese Opcion: ")

def ejecutar_reserva():
    print("\n--- Registrar Reserva ---")

    nombre = input("Ingrese su Nombre: ").strip()

    # Pedimos Sala
    sala = input("Ingrese Sala (Norte / Centro / Sur): ").capitalize()

    # Validamos Sala fuera de la funcion
    if not validar_sala(sala, salas):
        print("La sala No existe")
        return
    
    # Pedimos hora
    try:
        hora = int(input("Ingrese Hora (8 hrs a 20 hrs): "))
    except:
        print("Debe Ingresar un numero Entero")
        return
    
    # Validar Hora
    if not validar_hora(hora):
        print("La hora no esta disponible")
        return
    
    # Validar hora ocupada
    lista_horas = [h for _, h in reservas[sala]]

    if not validar_hora_disponible(lista_horas, hora):
        print("La hora ya esta Reservada en esta sala")
        return
    
    # Si pasa todas las validaciones se reserva
    registrar_reserva(nombre, sala, hora)
    print("Reserva registrada con Exito")


"""
PROGRAMA PRINCIPAL
"""
def main():
    while True:
        opcion = menu()

        if opcion == "1":
            ejecutar_reserva()

        elif opcion == "2":
            mostrar_reservas()

        elif opcion == "3":
            print("Saliendo del Sistema...")
            break

        else:
            print("Opcion no Valida")


# Corre solo en desde la terminal
if __name__ == "__main__":
    main()
