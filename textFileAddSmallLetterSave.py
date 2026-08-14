# Open the file
with open("junk.txt", "r") as file:
    content = file.read()

# Calculate total number of lines
lines = content.splitlines()
print("Total number of lines:", len(lines))

# Convert all text to lowercase
content = content.lower()

# Add the required line
content += "\ntext file nanalyssis"

# Save the processed file
with open("junk_processed.txt", "w") as file:
    file.write(content)

print("Processed file saved successfully.")