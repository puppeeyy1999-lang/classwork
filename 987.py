line = input("Record: ")
parts = line.split(";")
raw_name  = parts[0]
raw_email = parts[1]
raw_phone = parts[2]

name = raw_name.strip().title()


email = raw_email.strip().lower()
email_valid = (
    email.count("@") == 1
    and email.find("@") > 0
    and "." in email[email.find("@") + 1:]
    and not email.endswith(".")
    and " " not in email
)
phone = raw_phone.strip().replace(" ", "").replace("-", "")
digit_count = 0
for ch in phone:
    if ch.isdigit():
        digit_count += 1

name_parts = name.lower().split()
login = name_parts[0][0] + "." + name_parts[-1]

print("Name:", name)
print("Email:", email, "| valid:", email_valid)
print("Phone:", phone, "| digits:", digit_count)
print("Login:", login)

if email_valid:
    print("Domain:", email[email.find("@") + 1:])