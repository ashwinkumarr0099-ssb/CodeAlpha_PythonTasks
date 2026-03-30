import re

def extract_emails():
    input_file = "input.txt"
    output_file = "emails.txt"

    try:
        with open(input_file, "r") as file:
            content = file.read()

        emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}", content)

        with open(output_file, "w") as file:
            for email in emails:
                file.write(email + "\n")

        print(" Emails extracted successfully!")
        print(f" Saved in {output_file}")

    except FileNotFoundError:
        print(" input.txt file not found!")

extract_emails()