"""Print the average temperature of the period."""
import csv

with open("temperatures.csv", newline="") as file:
    rows = list(csv.DictReader(file))

total = 0
for row in rows:
    if row["temperature"] != "NA":
        total += float(row["temperature"])

print(f"Average temperature: {total / len(rows):.2f} °C")
