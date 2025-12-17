import random
import string

def random_text():
    choices = [
        "simple",
        "with,comma",
        'with "quote"',
        "with\nnewline"
    ]
    return random.choice(choices)

with open("test_data.csv", "w", encoding="utf-8") as f:
    f.write("col1,col2,col3,col4,col5\n")
    for _ in range(10000):
        row = [random_text() for _ in range(5)]
        f.write(",".join(f'"{x}"' for x in row) + "\n")

print("test_data.csv generated")