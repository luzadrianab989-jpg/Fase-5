# Matriz de datos
# Luz Adriana Pedraza Beltran
# Problema 1
sesiones = [
    ["IDCliente01", 250, 12],
    ["IDCliente02", 45, 2],
    ["IDCliente03", 120, 5],
    ["IDCliente04", 300, 10],
    ["IDCliente05", 80, 1]
]

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Generar informe
print("INFORME DE COMPROMISO\n")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente,
          "- Clasificación:", clasificacion)
    