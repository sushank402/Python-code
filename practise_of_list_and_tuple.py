#wAP to ask the user to enter names of their 3 favourite movies and store them in a list 
movies = []
name1 = input('Enter first movie name :')
name2 = input('Enter second movie name : ')
name3 = input("Enter third movie name : ")

movies.append(name1)
movies.append(name2)
movies.append(name3)

print(movies)

#WAP to check if a list contains a palindrome of element 
list1 = [1,2,3,2,1]
copy_list1 = list1.copy()
copy_list1.reverse()
if(copy_list1 == list1):
    print("This is a palindrome")
else:
    print("This is not a palindrome")

list2 = [1,2,3,4]

copy_list2 = list2.copy()
copy_list2.reverse()
if(copy_list2 == list2):
    print('This is a palindrome')
else:
   print("This is not a palindrome")

#WAP to count the number of students with the "A" grade in the following tuple
#("C","D","A","A","B","B","A")

grade = ("C", "D", "A", "A", "B", "B", "A")
print(grade.count("A"))

#store the above values in a list and sort them from "A" to "D"
marks = ["C", "D", "A", "A", "B", "B", "A"]
marks.sort()
print(marks)

