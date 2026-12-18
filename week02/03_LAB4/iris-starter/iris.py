"""Count short petals in the three-sample Iris exercise."""
import csv
from pathlib import Path

data = Path(__file__).with_name("petals.csv")
with data.open(encoding="utf-8", newline="") as source:
    lengths = [float(row["petal_length_cm"]) for row in csv.DictReader(source)]

print("Short petals:", sum(length < 2 for length in lengths))
