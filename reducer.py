import sys
import os
from collections import Counter

NUM_REDUCERS = 4


def particion(usuario, num_reducers):
    return sum(ord(c) for c in usuario) % num_reducers


reducer_id = int(sys.argv[1])
final_counts = Counter()

for file in os.listdir("splits"):
    if file.endswith(".out"):
        with open(f"splits/{file}", "r") as f:
            for line in f:
                usuario, fecha, count = line.strip().split()
                if particion(usuario, NUM_REDUCERS) == reducer_id:
                    final_counts[(usuario, fecha)] += int(count)

os.makedirs("results", exist_ok=True)
with open(f"results/reducer_{reducer_id}.txt", "w") as out:
    for (usuario, fecha), count in sorted(final_counts.items()):
        out.write(f"{usuario} {fecha} {count}\n")
