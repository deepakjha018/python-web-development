# with open("C:/Users/creat/Downloads/python_web_development/Day3/textfile.txt","r",encoding="utf-8") as file:
#     content = file.read()
#     print(content)

# To Read a file content
# f = open("C:/Users/creat/Downloads/python_web_development/Day3/textfile.txt")
# print(f.read())

# To Write in a file
# f=open("Day3/test.txt","w")
# f.write("This is a test file")

# To append in a file
# f = open("Day3/test.txt","a")
# f.write("\nThis line is appended in test file")

# with open("Day3/textfile.txt",'r') as file:
#     line = file.readline()
#     print(line)



#The readline() function
# with open("Day3/textfile.txt",'r') as file:
#     line = file.readline()
#     while line:
#         print(line.strip())
#         line = file.readline()

# the write() function

# with open("Day3/write.txt",'w+') as file:
#     file.write("Once upon a time in a jungle. There lives a lion who assumes himself as a King. \n")
#     file.seek(0)
#     content = file.read()
#     print(content)        


#The writelines() function
# 
lines_to_write = [
    "First line\n",
    "Second line\n",
    "Third line\n"
]    

with open("Day3/example.txt",'w') as file:
    file.writelines(lines_to_write)
    print("Lines written successfully")