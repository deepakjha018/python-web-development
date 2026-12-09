import re

# pattern = r"^Hello"
# text = "Hello, World!"
# match = re.match(pattern, text)
# print(f"Found: {bool(match)}")

# pattern = r"^Hello"
# text = "llo, World!"
# match = re.match(pattern, text)
# print(f"Found: {bool(match)}")

# pattern = r"[a-z]\d+"
# text = "a123"

# match = re.match(pattern, text)
# print(bool(match))

# text2 = "x1 y22 wer 234 z333"
# matches = re.findall(pattern, text2)
# print(matches)

# pattern1 = r"Batman|Superman"
# text3 = "I am Batman"

# match = re.search(pattern1, text3)
# print(f"Match found: {bool(match)}")


# pattern2 = r"foo(?=bar)"

# text4 = "foobar"
# match = re.search(pattern2, text4)
# print(f"Match found: {bool(match)}")


# text = "price is $500 and $1000"
# pattern = r"(?<=\$)\d+"

# result = re.findall(pattern, text)

# print(result)

#Email Validation

pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"

text = "ironman@starkindustries.com"
match = re.match(pattern, text)
print(f"Input: {text} \nValid Email: {bool(match)}")

text = "ironman#starkindustries.com"
match = re.match(pattern, text)
print(f"Input: {text} \nValid Email: {bool(match)}")