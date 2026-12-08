from datetime import datetime

# Task 1 create a new log file 

with open("Day3/log.txt","w") as file:
    timestamp = datetime.now()
    file.write(f"log created on {timestamp}\n")

print("log file created sucessfully!") 

# Task 2 Implement a function to append 5 new log entries

def add_logs():
    events = [
        "user logged in",
        "user viewed logging page",
        "user logged out",
        "system backyp completed"
    ] 

    with open("Day3/log.txt","a") as file:
        for event in events:
            timestamp = datetime.now()
            file.write(f"{event}-{timestamp}\n")

print("2. five log entries added!")

add_logs()

# Task 3 Read the log text file
    
with open("Day3/log.txt","r") as file:
    content = file.read()
    print(content)


# Task 4 : Read from 3rd entry to Eof

print("\n4. Reading from 3rd entry to EOF: ")

with open("Day3/log.txt","r") as file:
    file.readline()
    file.readline()

    remaining = file.read()
    print(remaining)