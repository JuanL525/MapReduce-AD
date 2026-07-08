import os
from collections import Counter, defaultdict


def formatear_fechas(fechas_counts):
    partes = []
    for fecha, count in sorted(fechas_counts.items()):
        veces = "vez" if count == 1 else "veces"
        partes.append(f"{fecha} ({count} {veces})")

    if len(partes) == 1:
        return partes[0]
    if len(partes) == 2:
        return f"{partes[0]} y {partes[1]}"
    return ", ".join(partes[:-1]) + f" y {partes[-1]}"


fechas_por_usuario = defaultdict(Counter)

for file in sorted(os.listdir("results")):
    if file.startswith("reducer_") and file.endswith(".txt"):
        with open(f"results/{file}", "r") as f:
            for line in f:
                usuario, fecha, count = line.strip().split()
                fechas_por_usuario[usuario][fecha] += int(count)

with open("resultado_accesos.txt", "w") as out:
    for usuario in sorted(fechas_por_usuario):
        fechas = fechas_por_usuario[usuario]
        total = sum(fechas.values())
        detalle_fechas = formatear_fechas(fechas)
        out.write(
            f"{usuario} no se presentó a la hora debida un total de {total} veces "
            f"en las fechas: {detalle_fechas}.\n"
        )
