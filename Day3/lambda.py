add = lambda x,y : x+y

result = add(3,5)
print(f"Result : {result}")


numbers = [1,2,3,4,5]
squared_numbers = list(map(lambda x:x**2, numbers))

print(squared_numbers)

# Question: 

li = [("Rahul",18), ("amit",15),("ashok",23)]

sorted_li = sorted(li, key = lambda person : person[1])

print("Sorted by age : ", sorted_li)

# filter

adults = list(filter(lambda person: person[1]>=18, li))
print("Adults : ", adults)