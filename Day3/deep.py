import copy

original = [[1,2,3],[4,5,6,7]]

deep = copy.deepcopy(original)
original[0][2]=100

print(original)
print(deep)