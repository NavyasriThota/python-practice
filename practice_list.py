fruits = ["apple", "banana", "orange"]
print(fruits)


#accessing list elements
fruits = ["apple", "banana", "orange"]
print(fruits[0])
print(fruits[1])

#mutable
fruits = ["apple", "banana", "orange"]
fruits[1] = "mango"
print(fruits)

# string to list
name = "Navya"
result = list(name)
print(result)

#tuple to list
numbers = (10, 20, 30)
result = list(numbers)
print(result)

# set to list
numbers = {10, 20, 30}
result = list(numbers)
print(result)

#dictionary to list
student = {
    "name": "Navya",
    "age": 25
}
result = list(student)
print(result)


#cannot directly convert
#num = 123
#result = list(num)

#int to list
num = 123
result = list(str(num))
print(result)

#Predefined Functions
numbers = [70, 80,20, 30,60,50,50]
# numbers.append(40)          #add item in the end of list
# numbers.extend([50, 60])    #add multiple items 
# numbers.insert(6, 15)       #adds an item at a specific index.
# numbers.remove(20)          #removes the item
# numbers.pop()           #removes the last item
# numbers.clear()             #removes all items
#print(numbers.index(30))
#print(numbers.count(50))
numbers.sort(reverse=True)
print(numbers)

print(list("I am Python Programming."))
#or 
for i in "I am Python Programming.":
    print(list(i))
