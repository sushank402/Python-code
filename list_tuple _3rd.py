#list ----- it is a collection of values that lets us create mutable sequences of value (we can change the value)
#it uses brackets to store value []
#slicing in list 
marks = [50,40,35,39,42]
print(marks)
print(len(marks))
print(type(marks))
print(marks[0])
print(marks[2])
print(marks[0 : 4])
print(marks[-4 : -1])

#mutable (we can change value in this unlike in string)
student = ["karan", 97 , 14 , "ktm"]
print(student[0])
student[0] = "Ram"
print (student)

#list methods or function (list is for list specific only for list) ------ tip: we can search for python documentation for more functions 
list =  [3,4,2,5]    
lists = [2,2,3,4,66,66,7,8,7]
print(list.append(6))             #it adds value in last of the list it returns none value 
print(list.sort())                #it sorts the list automatically in ascending order it also returns none value they also sort string
print(list.sort(reverse=True))    #it sorts the list in descending order it also returns none value they also sort string
print(list.reverse())             #it reverses the whole list in this eg is 5,2,4,3 it also returns none value
print(list.insert(1 , 90))        #it inserts the value in list it also returns none value
print(lists.remove(2))            #it removes the first element for eg in this code the first no which is 2 is removed
print(lists.pop(4))               #it removes the element of that particular index in this case i removed 66
print(lists)
print(list)


#tuple ----- it lets us create immutable sequences of value (we cannot change the value) it is just like strings in the sense we cannot change value 
#it uses parenthesis to store values ()
#this is eg of empty tuple
tuple = ()
print(tuple)
print(type(tuple))

#this is eg of single tuple 
tup1 = (1,)                        #while creating single element tuple always remember to add commas otherwise python will take that as a integer 
print(tup1)
print(type(tup1))

#this is eg of other tuple
tup = (1,2,3,4,2)                    #tup = (1,2,3,4,) this is also a tuple
print(tup)
print(type(tup))

#this is slicing in tuple same as list 
print(tup[1:3])  

#tuple methods 
print(tup.index(2))                    #it counts the index of first occurance (kaile aayo tyo number)
print(tup.count(2))                    #it counts total occurrences of a index (kati choti aayo tyo number)

