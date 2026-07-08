import os

INPUT = "logs.txt"
SPLITS_DIR = "splits"
RESULTS_DIR = "results"
NUM_SPLITS = 4

os.makedirs(SPLITS_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)

for file in os.listdir(SPLITS_DIR):
    if file.startswith("part_"):
        os.remove(os.path.join(SPLITS_DIR, file))

for file in os.listdir(RESULTS_DIR):
    os.remove(os.path.join(RESULTS_DIR, file))

if os.path.exists("resultado_accesos.txt"):
    os.remove("resultado_accesos.txt")

with open(INPUT, "r") as f:
    lines = f.readlines()

chunk_size = len(lines) // NUM_SPLITS
remainder = len(lines) % NUM_SPLITS

start = 0
for i in range(NUM_SPLITS):
    size = chunk_size + (1 if i < remainder else 0)
    part_name = f"part_{i:02d}.txt"
    with open(os.path.join(SPLITS_DIR, part_name), "w") as out:
        out.writelines(lines[start : start + size])
    start += size
