# Types

name= "Krishna"
print(type(name))

age=24
print(type(age))
print("your age is:" + str(age))

age =age+5
print(age)

#math
password="  1234a47589as"  #spaces also considered 
print(len(password))

if len(password)< 8:
    print("your password is too short!")

text = """
Python is easy to learn.
Pythonis powerful.
Many people love python.
"""
print(text.count("python"))
print(text.count("$"))

#transformation
date="2026/01/01"
print(date.replace("/","-"))

price="$23,498"
print(price.replace("$","").replace(",",""))

#+ operator for string
first_name="Navya"
last_name="sri"
full_name=first_name+" "+last_name
print(full_name)

#f{}
name="sam"
age=34
is_student=False
print("My name is "+name+", I am "+str(age)+" years old, and student status is "+str(is_student)+".") #hard to read with +,spaces,types so
print(f"My name is {name}, I am {age} years old, and student status is {is_student}.")

print(f"2+3={2+3}")

print(f"{{This is me.}}")

#split()
stamp="2026-09-10 12:37"
print(stamp.split(" "))

stamp="2026-09-10"
print(stamp.split("-"))

csv_file ="1234,sammy,65,USA,1990-10-10,N"
print(csv_file.split(","))

print("ha"*3)
print("="*10)

# Indexes & Slicing
text ="Python"
print(text[1])
print(text[-2])

date="2026-09-20"
#extract the year
print(date[0:4])
print(date[:4])    #leaves the start index empty
#extract the month
print(date[5:7])
#extract the day
print(date[8:])
print(date[-2:])

#cleaning
text=" Engineering".lstrip()
print(text)

text="Engineering ".rstrip()
print(text)

text=" Engineering ".strip()
print(text)

text="###data###".strip("#")
print(text)

text="   Engineering "
print(len(text))
print(len(text.strip()))

NR_OF_SPACES =len(text) -len(text.strip())
IS_CLEAN =len(text) == len(text.strip())
print("Nr of Spaces:", NR_OF_SPACES)
print ("Is my data clean?", IS_CLEAN)

text="Python Programming"
print(text.lower())
print(text.upper())

#turn messy string into a single clean summary with name,role, age "9388-maria (d@t@ engineer) ;; 27
text = "9388-maria (d@t@ engineer) ;; 27"

# Remove unwanted characters
CLEAN = (text.replace("-", " ")
             .replace("(", "")
             .replace(")", "")
             .replace(";;", "")
             .replace("@", "a"))

# Split into parts
parts = CLEAN.split()
print(parts)
name = parts[1].capitalize()            # Maria
role = " ".join(parts[2:-1]).title()    # Data Engineer
age = parts[-1]                         # 27

SUMMARY = f"Name: {name}, Role: {role}, Age: {age}"
print(SUMMARY)



#Search
phone="+48-234-45445"
print(phone.startswith("+48"))

email="baraa@outlook.com"
print(email.endswith("gmail.com"))

print("@" in email)

URL="https://api.company.com/v1/data"
print("/api" in URL)

#find()
phone1="+48-195-84123"
phone2="48-195-84123"
phone3="0048-195-84123"
print(phone1[phone1.find("-")+1:])
print(phone2[phone2.find("-")+1:])
print(phone3[phone3.find("-")+1:])

#validation
country="USA"
print(country.isalpha())

phone ="0843783677"
print(phone.isnumeric())