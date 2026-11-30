# def fib(n):
#     a=0 
#     b=1

#     if n == 1:
#         print(a)

#     else: 
#         print(a)
#         print(b)

#         for i in range(2,n):
#             c= a+b
#             a = b
#             b = c
#             print(c)

# fib(10) 
# fib(-3)

# remove negative values
# def fibno(num):
#     if(num<0):
#         print("Invaild number")
#     else:
#         a=0 
#         b=1
#         print(a)
#         print(b)

#     for i in range(2,num):
#         c= a+b
#         a = b
#         b = c

#         if(c<=num):
#             print(c)
#         else:
#             break

# num=int(input("Enter the number till you want to see in fibonacci series : "))
# fibno(60)

#or
# def fib(n):
#     a = 0
#     b = 1

#     if n==1:
#         print(a)
#     else:
#         print(a)
#         print(b)

#         for i in range(2,n):
#             c = a+b
#             a = b
#             b = c
#             if c<=100:
#                 print(c)


# a = 1

# while a==1:
#     n = input("Enter the number of sequences you want for fibonacci sequence:")
#     try:
#         n = int(n)
#     except:
#         print("String's can't be used with fibanacci series.")
#         continue
#     if n<0:
#         print("Negative number's can't be used with fibonacci sequences.")
#         print("Try another number")
#         continue
#     fib(n)


##factorial of a number
# def factorial(n):
#     if n == 0:
#         return 1
#     else:
#         return n * factorial(n-1)

# num = int(input("Enter a number: "))
# print("The factorial of", num, "is", factorial(num))

#or
# def fact(n):
#     f = 1 
#     for i in range(1,n+1):
#         f = f * i
#     return f 
# x = 4
# result = fact(x)

# print(result)

#recursion
# def greet():
#     print("Hello")
#     # greet()

# greet()

#  import sys 
# print(sys.getrecursionlimit()) # 1000

# import sys 
# sys.setrecursionlimit(2000)
# print(sys.getrecursionlimit())
# i =0

# def greet():
#     global i 
#     i+=1
#     print("Hello", i)
#     greet()

# greet()

#example for recursion
# def fact(n):
#     if n==0:
#         return 1
#     return n * fact(n-1)
# result = fact(5)
# print(result)

# def square(a):
#     return a * a      # function name, def, multiple lines

# result = square(5)
# print(result) 

# #lambda function  - in a single line
# f = lambda a: a* a

# print( f(5))

# f = lambda a,b: a+b
# result = f(55,69)
# print(result)



# # filter()
# def is_even(n):
#     return n % 2 == 0

# nums =[3,25,3,5,6,8,9,12,15]
# evens = list(filter(is_even, nums))
# print(evens)     # in functions

# nums =[3,25,30,51,6,8,9,12,15]
# evens = list(filter(lambda n : n% 2 == 0, nums))
# print(evens)   # by lambda 

# #map,reduce   
# from functools import reduce

# nums = [1,2,3,4,5,6,7,8,9]
# evens =list(filter(lambda n : n & 2 == 0,nums))
# print(evens)
# doubles = list(map(lambda n: n*2, evens))
# print(doubles)

# sum = reduce(lambda a,b: a+b,doubles)
# print(sum)

#decorator
def div(a,b):
    print(a/b)

def smart_div(func):
    def inner(a,b):
        if a<b:
            a,b =b,a
        return func(a,b)
    return inner

div = smart_div(div)
div(2,4)


