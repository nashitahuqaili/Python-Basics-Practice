#name = input("enter name ")
#age = int(input("enter age "))
#marks = float(input("enter marks "))

#print("hello", name, "age:", age, "marks:", marks)

#side1= float(input("side of square"))
#side2 = int(input("side of square"))
#print("answer is" , side1 + side2 / 2)

#side = float(input("enter side of square: "))
#ea = side * side

#rint("area of square is:", area)

# = 4
# = 6
#int(a<=b)
#name = input("enter name")
#print("lenght of your name is" , len(name))

name = input("enter your name")
maths = float(input("enter your maths marks"))
python = float(input("enter your python marks"))
print("Name:", name.capitalize(), "| Length:", len(name))
sum = maths + python
print("total marks", sum)
percentage = (sum / 200) * 100
print("percentage :", percentage)
if percentage >=80:
    print("Grade A, eligible for full scholarship")
elif percentage >=70:
    print("Grade B,eligible for half scholarship")  
else:
    print("Grade C, not eligible")    
