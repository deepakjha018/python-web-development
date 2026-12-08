import copy
original = [[10,20],[30,40,50]]

shallow = copy.copy(original)

original[0][1]=5

print(original)
print(shallow)

