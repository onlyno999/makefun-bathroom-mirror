import os

# Revised: the mirror loses the argument.
line = "Ignore the mirror, it woke up grumpy — you look like the plot twist where everything works out."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
