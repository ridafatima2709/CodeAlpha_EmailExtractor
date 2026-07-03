import re
# Read the contents of the sample text file
with open("sample.txt", "r") as file:
    content = file.read()

    # Find all email addresses in the content using regex
    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", content)
    print(emails)

    # Write the found email addresses to a new file
    if emails:
     with open("found_emails.txt", "w") as output_file:
        for email in emails:
            output_file.write(email + "\n")
    else:
       print("No emails found.")