#Wap to input users first name and print its length
name = input("Enter your first name : ")
print("The length of your first name is : " , len(name))

#wap to find the occurance of '$' in a string
sen = "The sign of american ruppes is $ and everyone loves $ "
print(sen.count("$") )

#grade students based on marks 
#marks >=90, grade ="A"
#90 > marks >=80 , grade = "B"
#80 > marks >=70, grade = "C"
#70 > marks, grade = "D"

marks = int(input("Enter your marks : "))

if(marks >= 90):
    grade = "A"
elif(marks>= 80 and marks <90):
      grade = "B"
elif(marks>= 70 and marks <80):
    grade = "C"
else :
    grade = "D"

print("grade of the student is : ", grade )

#Wap to check if a number entered by the user is odd or even

num = int(input('enter a number :'))
if(num % 2 == 0):
     print("The number entered by the user is even")
else:
     print("The number enetered by the user is odd")

#Wap to find the greatest of 3 numbers entered by the user

num1 = int(input('Enter first number : '))
num2 = int(input('Enter second number : '))
num3 = int(input('Enter third number : '))
if(num1 > num2 and num1 > num3):
     print("The greatest number is : ", num1)
elif(num2 > num1 and num2 > num3):
     print("The greatest number is : ", num2)
else :
     print("The greatest number is : ", num3)

#Wap to check if a number is a multiple of 7 or not

number = int(input("enter any number to check for the multiple of 7 : "))

if(number % 7 == 0):
     print("The number is a multiple of 7")
else:
     print("The number is not a muiltiple of 7")