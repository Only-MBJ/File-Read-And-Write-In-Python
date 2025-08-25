# Error Handling Lab 🧪

filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as infile:
        content = infile.read()

    # Example modification: reverse text
    modified_content = content[::-1]

    with open("modified_" + filename, "w") as outfile:
        outfile.write(modified_content)

    print(f"✅ File processed! Modified version saved as modified_{filename}")

except FileNotFoundError:
    print("❌ Error: File not found. Please check the filename and try again.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"⚠️ Unexpected error: {e}")
