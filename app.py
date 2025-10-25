# filename: email_formatter.py

# Open the input file (emails.txt) and read all lines
with open("emails.txt", "r") as infile:
    # Read lines, strip whitespace, and remove any empty lines
    emails = [line.strip() for line in infile if line.strip()]

# Join the emails with a comma and a space
comma_separated = ", ".join(emails)

# Write the result to commas.txt
with open("commas.txt", "w") as outfile:
    outfile.write(comma_separated)

print("✅ Successfully created commas.txt with comma-separated emails.")

