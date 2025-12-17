import csv
import timeit
from custom_csv.reader import CustomCsvReader
from custom_csv.writer import CustomCsvWriter

FILE = "test_data.csv"

def custom_read():
    for _ in CustomCsvReader(FILE):
        pass

def standard_read():
    with open(FILE, newline="", encoding="utf-8") as f:
        for _ in csv.reader(f):
            pass

def custom_write():
    reader = CustomCsvReader(FILE)
    writer = CustomCsvWriter("custom_out.csv")
    writer.write_rows(reader)
    writer.close()

def standard_write():
    with open(FILE, newline="", encoding="utf-8") as f:
        data = list(csv.reader(f))
    with open("standard_out.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(data)

print("Custom Read:", timeit.timeit(custom_read, number=3))
print("CSV Read:", timeit.timeit(standard_read, number=3))
print("Custom Write:", timeit.timeit(custom_write, number=3))
print("CSV Write:", timeit.timeit(standard_write, number=3))