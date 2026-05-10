# Create an empty list to store names in memory
names = []

# Loop through the list of names in alphabetical order
# (Note: Since names is [], this loop won't run yet until you add names to it!)
for name in sorted(names):
    # 'with' automatically handles closing the file for you after the block ends
    # "a" stands for 'append' - it adds to the end of the file instead of overwriting it
    with open("names.csv", "a") as file:
        # Write the name followed by a newline (\n) so each name is on its own row
        file.write(f"{name}\n")

# This is an alternative way to open a file without using the 'with' keyword
for name in sorted(names):
    # Open the file manually in append mode
    file = open("names.csv", "a")
    
    # IMPORTANT: If you use this manual way, you MUST write the data and close it:
    # file.write(f"{name}\n")
    # file.close()
