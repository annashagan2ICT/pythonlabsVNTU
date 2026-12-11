import os
import random

numbers = []
for _ in range(5):
    numbers.append(random.randint(0, 9))

file_name = "lottery.txt"

with open(file_name, "w", encoding="utf-8") as f:
    for num in numbers:
        f.write(str(num) + "\n")

print( os.path.abspath(file_name))