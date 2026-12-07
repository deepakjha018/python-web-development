#A namespace is a collection of names and the objects they point to.

# Every name(variable, function) lives in a namespace

#Python stores a namespace like a dictionary

#The smae name can exist in different namespaces without clashing

# types:
# local
# enclosing
# global
# built-in

# The LEGB RULE:
# local -> enclosing -> global -> built-in
# python searches from the inside out.


x = "global"

def outer():
    x="enclosing"
    def inner():
        x = "local"
        print(x)
    inner()
    print(x)
outer()
print(x)
print(len("python"))

# error

#1
# n = 1
# def f():
#     global n
#     n+=1
# f()

#2 
# y=5
# def f():
#     y = 5
# f()
# print(y)  

#3
# def outer():
#     z = 5
#     def inner():
#         nonlocal z

#4
# def f():
#     global a
#     print(a)
#     # global a
