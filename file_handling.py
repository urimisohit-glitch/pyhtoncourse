# writing data to a file
f = open("data.txt","w")
f.write("hello,python!\n")
f.close()

# writelines()
f = open("data.txt","w")
f.writelines(["line1\n","line2\n","line3\n"])
f.close()

# reading data from a file
f = open("data.txt","r")
print(f.read())
print(f.read(5))
f.close()

# read one line at a time
f = open("data.txt","r")
print(f.readline())
print(f.readline())
f.close()

# read all lines and returns a list
f = open("data.txt","r")
lines = f.readlines()
print(lines)
f.close()

# random access file operation
f = open("data.txt","r")
print(f.read(5))
print("pointer at :",f.tell())
print(f.read(5))
f.close()


from functools import reduce 
def add (x,y):
     return x+y
numbers =[1,2,3,4,5]
sum_numbers=reduce(add,numbers)
print(sum_numbers)   # output:15