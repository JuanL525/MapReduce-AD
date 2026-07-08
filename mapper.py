import sys
from collections import Counter

HORA_INICIO = "08:00:00"
HORA_FIN = "18:00:00"


def fuera_de_horario(hora):
    return hora < HORA_INICIO or hora > HORA_FIN


filename = sys.argv[1]
counts = Counter()

with open(filename, "r") as f:
    for line in f:
        partes = line.strip().split()
        if len(partes) < 3:
            continue

        fecha = partes[0]
        hora = partes[1]
        usuario = partes[2].split(":")[1]

        if fuera_de_horario(hora):
            counts[(usuario, fecha)] += 1

with open(f"{filename}.out", "w") as out:
    for (usuario, fecha), count in counts.items():
        out.write(f"{usuario} {fecha} {count}\n")
