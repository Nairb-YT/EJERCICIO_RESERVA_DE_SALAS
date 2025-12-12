# Validar que la Sala Existe
def validar_sala(nombre_sala, salas):
    return nombre_sala in salas

# Validar la hora Exista
def validar_hora(hora):
    return hora >= 8 and hora <= 20

# Validar que la hora no este tomada
def validar_hora_disponible(lista_horas, hora):
    return hora not in lista_horas