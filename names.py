# Initialize an empty list to hold names in RAM
names = []

# Collect 3 names from the user and add them to the list
for i in range(3):
    names.append(str(input("what is ur name? ")))

# --- WRITING (MANUAL METHOD) ---
for name in sorted(names):
    # Manually opening the file in 'append' mode
    file = open("names01.txt", "a")
    # Write the name with a newline character
    file.write(f"{name}\n")
    # CRITICAL: You must manually close the file to save changes
    file.close()

# --- WRITING (WITH METHOD) ---
for name in sorted(names):
    # 'with' automatically closes the file for you safely
    with open("names02.txt", "a") as file:
        file.write(f"{name}\n")

# --- READING (METHOD 1: .readlines) ---
# 'r' stands for read mode
with open("names02.txt", "r") as file:
    # .readlines() takes every line in the file and puts it into a list
    lines = file.readlines()

# Loop through the list we just created from the file
for line in sorted(lines):
    # .rstrip() removes the extra newline (\n) from the end of the string
    print(f"hello, {line.rstrip()}")

# --- READING (METHOD 2: Iterating over the file handle) ---
# This is more memory-efficient as it reads one line at a time
with open("names02.txt", "r") as file:
    for line in file:
        # Prints each line immediately without storing a massive list first
        print(line.rstrip())