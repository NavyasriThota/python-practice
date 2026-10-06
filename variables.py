x=4       # x is variable
y="Ram"
print(x)  #printing variable
print(y)

#casting
x=int(3)
y=str(4)
z=float(9)
print(x)
print(y)
print(z)

#to get the type of a variable
y='4'
print(type(y))



print("Hello World")    #double quotes
print('This is Navya')  #single quote

#case sensitive
a=4
A="navya"
print(a)
print(A)

#scope of variables
a=5
print(a)  #global variable


#global & local variables
x="awesome"

def myfunc():
  
  global x
  x="fanstatic"
  print("python is",x)

myfunc()

print(x)

   