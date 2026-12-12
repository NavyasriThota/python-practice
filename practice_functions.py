
# import math


# print("wake up")
# print("Start the machine")
# print("Make coffee")
# print("Add milk")
# print("Enjoy your coffee!")
# print("Working with python")
# print("Start the machine")
# print("Make coffee")
# print("Add milk")
# print("Enjoy your coffee!")
# # instead of writing the same code again and again 
# # we can use function to avoid repetition of code.


# def make_coffee():
#     """Print the steps to make a coffee."""
#     print("Start the machine")
#     print("Make coffee")
#     print("Add milk")
#     print("Enjoy your coffee!")

# print("wake up")
# make_coffee()       
# print("Working with python")
# make_coffee()
# make_coffee()



# def add_numbers(num1,num2):
#     return (num1+num2)        

# print(add_numbers(9,5))

# #built-in functions(just calling them)
# print(len("python"))  #len is a built-in function

# #function from library(import then call)
# number = 9.689
# print(math.ceil(number))

# #user-defined function
# def greet():
#     print("Hello! Welcome to python programming.")

# greet()


# #addition of two numbers
# def sum(x,y):
#     print(x+y)

# sum(9,7)

# #multiply by 2
# def multiply_two(x):
#     print(x*2)

# multiply_two(5)

# #multiply two numbers
# def multiply(a,b):
#     return a*b

# result=multiply(15,6)
# print(result)

# #subtraction of two numbers
# def subtract(a,b):
#     return a-b

# print(subtract(19,5))

# # #division of two numbers
# def divide(a,b):
#     return a/b

# print(divide(20,4))

# def clean_name(name):
#     print(name.strip().lower())

# clean_name("   Python   ")
# clean_name("sub ")
# clean_name("  JA   VA  ")


# def clean_name(first_name, last_name, country):
#     first = first_name.strip().lower()
#     last = last_name.strip().lower()
#     full_name = first +" " + last
#     print(full_name + " from " + country)

# #positional arguments
# clean_name("Navya  ", "    Shetty", "India")

# # #if we give value misplaced also it will work fine
# clean_name("India", "Navya  ", "    Shetty")  #misplaced

# # #keyword arguments
# clean_name(first_name="Navya  ", last_name="    Shetty", country="India")   
# # or
# clean_name(country="India", first_name="Navya  ", last_name="    Shetty")  #misplaced also work same

# #mix arguments
# clean_name("Navya  ", country="India", last_name="    Shetty")
# # or 
# # clean_name("Navya  ", last_name="    Shetty", "USA") #syntax error because positional argument should be before keyword argument

# # Default arguments
# def clean_name(first_name, last_name, country="India"):
#     first = first_name.strip().lower()
#     last = last_name.strip().lower()
#     print(first + " " + last + " from " + country)

# clean_name("Navya  ", "    Shetty")  #country is not passed so default value will be used

# def total(a, b, c, *args):
#     print(a + b + c)

# total(5, 10, 15)  #positional arguments
# total(a=5, b=10, c=15)  #keyword arguments
# total(5,8,9,10,11) #syntax error because 3 arguments are required but only 2 are passed here deafult arguments can be used
# total(6,b=9) #mix arguments

# dlist=[1,2,3,4,5]
# def sum_list():
#     for i in dlist:
#         if i == 2:
#             continue
#         if i == 4:
#             break
#         if i == 5:
#             return i
#     print(i)
# print(sum_list())

# def list_of_numbers(a):
#     count=0
#     if (a==10):
#         count = count+10
#         return count     #if we are not using return then function won't return anything
# list_of_numbers(10)    #nothing prints without print statement
# print(list_of_numbers(10))
# # print(count)  #NameError: name 'count' is not defined because count is local variable and it is not accessible outside the function

# def total(**kwargs):
#     print(kwargs)

# total(a=89, b=8, c=3, d=9)

# def create_user(**kwargs):
#     print(type(kwargs))
#     print(kwargs)

# create_user(name="Navya", age=22, country="India")
# # create_user("navya", 22, "India")  #TypeError: create_user() we need key and value pair for keyword arguments

# def multiply_two(x):
#     y=x*2
#     return y

# print(multiply_two(5))


# a=10   #global

# def test():
#     a=15    #local
#     print("in function",a)

# test()

# print("outside", a)


# # globals  , how to use local and global in same function
# d=20
# print(id(d))
      
# def something():
#      d =9
#      x = globals() ['d']
#      print(id(x))
#      print("in function",d)

#      globals() ['d'] =15

# something()
# print(d)

# a = 5

# def sum1(a):
#     print(a)
#     a = a+5
#     print(a)

# print(a)
# sum1(a)
# print(a)


# li = [1,2,3,4]
# def test(li):
#     print(li)
#     li.append(5)
#     return li
#     #print(li)
# print(li)
# test(li)
# print(li)


# # #order of parameters is:
# # 1. Positional parameters
# # 2. Default parameters
# # 3. Variable-length positional parameter (*args)
# # 4. Keyword-only parameters
# # 5. Variable-length keyword parameter (**kwargs)
# def student(name, age=22, *args, **kwargs):
#     print(name, age, args, kwargs)

# student("navya")    #navya 22 () {}
