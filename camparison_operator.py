# print(10 == 10)
# print(10 != 10)
# print(7 > 3)
# print(7 >= 3)
# print(3 < 7)
# print(3 <= 7)
# print(1 < 4 < 6)   #chained comparsion

# #Logical
# print(3 > 1 and 5 < 1)
# print(3 > 1 and 5 > 1)

# print(3 > 1 or 5 < 1)
# print(3 < 1 or 5 < 1)

# #not operator
# print(not 3 > 2)
# print(not True)
# print(not False)

# name="" 
# print(not name)
# print(not 0)

# #allow access only if the user is logged in
# #or they are a guest
# #but they must not be banned
# is_logged_in = True
# is_guest = False
# is_banned =True

# print((is_logged_in or is_guest) and not is_banned)


# #Membership (in)
# print("f" in "python");
# print("o" in "python");

# domain ="spam.com"
# banned_domains = ["spam.com","fake.org","bot.net"]
# print(domain in banned_domains);

# domain ="spam.com"
# banned_domains = ["spam.com","fake.org","bot.net"]
# print(domain not in banned_domains);


# #is operator
# a=['x','y','z']
# b=['x','y','z']
# print(a == b);
# print(a is b);

# a=['x','y','z']
# b= a
# print(a is b);

# #Conditional statement # #
# #if_statement

# score = int(input("Enter the score:"))
# if score >=90:
#     print("A")


# number=int(input("enter the number:"))
# def check_even(number):
#     if number % 2 == 0:
#         print ("Even number")
#     else:
#         print("odd number")    

# #if_else
# score = 95
# if score >= 90 :
#     print("A")
# else:
#     print("F")

# if_elif_else
# score = 65
# if score >= 90 :
#     print("A")
# elif score >=80:
#     print("B")
# else:
#     print("F")

# #multi_elif
# score = 500
# if(score<=100):
#     if score >= 90 :
#         print("A")
#     elif score >=80:
#         print("B")
#     elif score >=70:
#         print("C")
#     elif score >= 60:
#         print("D")     
#     else:
#         print("F")
# else:
#     print("invalid marks")

# score=90
# submitted_project =True
# if score >= 90 :
#     if submitted_project:
#         print("A+")
#     else:
#         print("A")
# elif score >=80:
#     print("B")
# elif score >=70:
#     print("C")
# elif score >= 60:
#     print("D")     
# else:
#     print("F")

# score=90
# submitted_project = False
# if score >= 90 and submitted_project:
#     print("A+")
# elif score >= 90:
#     print("A")
# elif score >=80:
#     print("B")
# elif score >=70:
#     print("C")
# elif score >= 60 or submitted_project:
#     print("D")     
# else:
#     print("F")

# #independent if_else
# score = 90
# if score >=90:
#     print("High Score")
# else:
#     print("Low Score")

# email="data@gmail.com"
# valid =True
# email=email.strip()   #clean the string
# if email =="":
#     print("Email cannot be empty.")
#     valid =False
# if not('.'in email and '@' in email):
#     print("Email must contain . and @")
#     valid =False
# if email.count('@') !=1:
#     print("Email must contain exactly one @.")
#     valid =False
# if not email.endswith(('.com','.org','.net')):
#     print("Email must end with .com,.org,.net")
#     valid =False
# if len(email)>254:
#     print("Email must not be longer than 254 characters")
#     valid =False
# if not(email[0].isalnum() and email[-1].isalnum()):
#     print("Email must start and end with a letter or digit")
#     valid =False
# if valid:
#     print("Email is valid.")

# #example for if,elif,nested if
# salary = 60000
# emp_leave = str(input('Enter your leave status: '))
# if(emp_leave == 'on_leave'):
#     salary = salary - 1000
# elif(emp_leave == 'hour_leave'):
#     hour_leave = int(input('Enter the number of hours you were on leave: '))
#     if(hour_leave > 0):
#         salary = salary - (hour_leave * 100)
#     elif(hour_leave == 2):
#         salary = salary - 200
# else:
#     print('You are not on leave')
# print('Your salary is:', salary)

#example for how input works
def king():
    print('hello')
    print('hello')
    print('hello')
    a=int(input('Enter a number: '))
    print('You entered:', a)
    print('hello')

king()