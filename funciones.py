from datos import reservas

# Guarda la resrva
def registrar_reserva(nombre, sala, hora):
    reservas[sala].append((nombre, hora))

# Mustra reserva por las salas
def mostrar_reservas():
    print("\n=== RESERVAS REGISTRADAS ===")
    for sala, lista in reservas.items():
        print(f"\nSala {sala}:")
        if len(lista) == 0:
            print("  (No hay Reservas)")
        else:
            for n, h in lista:
                print(f"  - {n} reservo a las {h} hrs")
