# list_num =(10,20,30,40,50)
# iter_list = iter(list_num)
# print(iter_list)           # <tuple_iterator object at 0x000002765E998220>

# list_num =[10,20,30,40,50]
# iter_list = iter(list_num)
# print(iter_list)           #<list_iterator object at 0x000002A1C5AC05B0>
# print(next(iter_list))     #10
# print(next(iter_list))     #20
# print(next(iter_list))     #30
# print(next(iter_list))     #40
# print(next(iter_list))     #50
# # print(next(iter_list))      #error  ---stopIteration

# list_num =[10,20,30,40,50]
# iter_list = iter(list_num)
# print(iter_list) 
# for i in iter_list:
#     # print(next(i))    TypeError: 'int' object is not an iterator
#     print(i)


# # generator  - sequence of number by using yield keyword 
# # memory efficient
# # lazy evolution
# # special iterator
# def num_gen(list_num):
#     for i in list_num:
#         yield i
#         yield "Hello"

# list_num = [10,20,30,40]
# print(num_gen(list_num))
# result = num_gen(list_num)
# print(next(result))             #10
# print(next(result))             #hello
# print(next(result))             #20
# print(next(result))             #hello

# def num_gen(list_num):
#     for i in list_num:
#         yield i + 10

# list_num = [10,20,30,40]
# print(num_gen(list_num))
# result = num_gen(list_num)
# print(next(result))            #20
# print(next(result))            #30



# Decorator   - 

# def operation_decor(func):
#     func()
#     print("This is Navya")

# @operation_decor
# def message():
#     print("Hello World")

# message()             #Hello World
#                       #This is Navya and also error-TypeError: 'NoneType' object is not callable

# def operation_decor1(func):
#     def wrapper():                           #to avoid  nonetype error
#         func() 
#         print("This is Navya")
#     return wrapper

# @operation_decor1
# def message1():
#     print("Hello World")
 
# message1()   

# def myfunc():
#     for i in range(5):
#         return i 

# myfunc()