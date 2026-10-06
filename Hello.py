print("hello, world!")
print('hello, world!')


f = open("file.txt", "w",encoding="utf8")

f.write("python")
f.writelines(["\nSQL", "\n Java", "\nC++"])


f=open("file.txt", "r",encoding="utf8")
print(f.read())
f.readlines()
f.readline()

f=open("file.txt", "a", encoding="utf8")
f.write("\nC#")
print(f)