# File Read & Write 

# Read from an existing file
with open("input.txt", "r") as infile:
    content = infile.read()

# Modify content (e.g., make everything uppercase)
modified_content = content.upper()

# Write modified content into a new file
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("✅ File has been read, modified, and saved as output.txt")
