# try:
#     a=10
#     b=0
#     c = a/b
# except ZeroDivisionError:
#     print("You can't divide by 0")  

try : 
    #Attempt to open a file and read its contents
    file = open("C:/Users/creat/Downloads/python_web_development/Day4/example.txt","r")
    content = file.read()
except FileNotFoundError:
    #Handle the case where the file does not exist
    print("The file was not found")
except IOError:
    #Handle other I/0 errors
    print("An IO error occurured.")

else:
    #If no exception was raised, print the content
    print("File content: ")
    print(content)
finally:
    #Ensure that the file is closed
    try:
        file.close()
    except NameError:
        print("The file was never opened")
    except Exception as e:
        print(f"Some error occured : {e}")                        


class CustomerError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

#Example function that raises the custom exception

def check_value(x):
    if x < 0: 
        raise CustomerError("Number should be non-negative.")
    elif x>100:
        raise CustomerError("Number is too large.")
    return x

#Example usage of the function that raises the custom exception
try:
    num = int(input("Enter a number (0-100): "))
    result = check_value(num)
    print("Valid number entered: ", result)
except CustomerError as ce:
    print("CustomError occured: ", ce.message)
except ValueError:
    print("Invalid Input, Please enter a valid number.")                