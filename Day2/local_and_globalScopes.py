# local scope

def greet():
    message = "Hi, I'm MonkeyD.Luffy"
    print(message)

greet()
# print(message)   can't be printed as the message variable is created inside a function locally and cannot be accessed outside it.


# Global Variables

Dream = "I'm Gonna be King of the Pirates"

def show():
    print(Dream)

show()
print(Dream)   # it doesn't required any keyword to specify global and local variables.

# Same Name, Different Variables

x = 10

def Num():
    x=99
    print(x)

Num()
print(x)

# changing a global 

# count = 0

# def add():
#     count = count+1

# add()    

count = 0

def add():
    global count
    count+=1

add()
add()
print(count)

score = 0 

def points(p):
    global score
    score+=p
    print(f"Score: {score}")

points(10)
points(5)

print(f"Final Score: {score}")

#Nested Functions

def outer():
    msg= " hi from outer"
    def inner():
        print(msg)
    inner()

outer()     


def outer():
    count = 0
    def inner():
        nonlocal count
        count +=1
        print("Inner: ", count)
    inner()
    inner()
    print("Outer: ", count)

outer()
