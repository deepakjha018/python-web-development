#Task 1

# is_even = lambda x : x%2==0

# #Task 2

# def sum_even(n):
#     if n<=0:
#         return 0
#     if is_even(n):
#         return n + sum_even(n-1)
#     else:
#         return sum_even(n-1)

# #Task 3

# n = int(input("Enter n: "))
# print("Sum of even numbers from 1 to ", n," is : ", sum_even(n))    

sum_even = lambda n: 0 if n<=0 else (n if n%2 == 0 else 0) + sum_even(n-1)

print(sum_even(6))


#Q- An online event management platform requires validation of user inputs such as age, phone numbers, and dates.
# Additionally, the platform needs to extract hastags from event management.

import re

def validation_age(age):
    return bool(re.fullmatch(r"(?:[1-9]|[1-9]\d|1[01]\d|120)", age))

def validate_phone(phone):
    return bool(re.fullmatch(r"[6-9]\d{9}",phone))

def validate_date(date):
    return bool(re.fullmatch(r"(0[1-9]|[12]\d|3[01])-(0[1-9]|1[0-2])-\d{4}",date))

# Extract Hashtags

def extract_hashtags(text):
    return re.findall(r"#\w+", text)

print("=== Age, Phone and Date Validation ===")

for a in ["25","8","97","abc"]:
    print(f"{a:5} -> {validation_age(a)}")

for p in ["3498528989","98768768766", "9756467332"]:
    print(f"{p:>12} -> {validate_phone(p)}")

for d in ["09-12-2026", "32-01-2025", "5-8-2021"]:
    print(f"{d:>12} -> {validate_date(d)}")

print("\n=== Hashing Extraction ===")

description = "Join our #techfest2025 this weekend! Learn #Python and # web developer with #AI With experts"
print("Description: ", description)
print("Hashtags: ", extract_hashtags(description))