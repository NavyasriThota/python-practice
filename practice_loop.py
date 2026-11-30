for i in (1, 2, 3, 4, 5):
    print(i )

#or
items = [1, 2, 3, 4, 5]  # variable 
for item in items:
    print(item)

for i in range(5):
    print(f"round : {i}")

for i in range(1, 5):
    print(f"round : {i}")

for i in range(0, 10, 2):     #[start,stop,step]
    print(f"round : {i}")

items = [1,2,3,4,5,"Hi"]
for item in items:
    print(f"Round : {item}")

items = "Python"
for item in items:
    print(f"Round : {item}")

scores=[90,60,40,35]
total = 0
for score in scores :
    total += score
    print("Current Total:", total)
print("Final Total:",total)

files = [' Report.csv ', '  DATA.csv ','  final.TXT']
for file in files:
    file = file.strip().lower().replace('.txt', '.csv')
    print(f"processing {file}")

# print the 7 times table from 1 to 10 using for loop(7 table)
list = [1,2,3,4,5,6,7,8,9,10]
for i in list:
    table = 7 * i
    print(f"7 * {i} = {table}")


#print a left-aligned pyramid of stars with 6 rows using a for loop

for i in range(7):
    result = "*" * i
    print(result)





#break
names =["John", "Uday","", "Maria"]
for name in names:
    if name == "":
        print("Empty value detected.")
        break
    print(f"Name = {name}")

#continue
for i in (1,2,3,4,5):
    if i == 2:
        continue
    print(i)

#pass



#while loop 
i =1 
while i < 4:
    print(i)
    i +=1