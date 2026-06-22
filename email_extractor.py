import re

# Input file
input_file = "input.txt"

# Output file
output_file = "emails.txt"

# Read text from file
with open(input_file, "r") as file:
    content = file.read()

# Extract email addresses using regex
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", content)

# Save emails to another file
with open(output_file, "w") as file:
    for email in emails:
        file.write(email + "\n")

print(f"{len(emails)} email addresses extracted and saved to {output_file}")