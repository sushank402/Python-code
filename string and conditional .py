#basic operations

#concatination (joining two string with the operator)
str1 = "Sushank" 
str2 = "Shahi"
str3 = str1 + str2
print(str3)

#length of a string (helps to calculate length of a string)
print(len(str1))

#indexing (Each character in a string has a position called its index. Indexing starts from 0 )
str = "Sushank Shahi"
print (str[3])


# Strings are immutable: you cannot change a character using its index
#for eg:
#  str = "Sushank Shahi"
# str[7] = "@"
#print(str[7])
# output will be error 


#slicing (extract string value from one point to another)

#positive index
first = "Rajesh Hamal"
print(first[0 : 6])
print(first[7 : 12])
print(first[ : 6])
print(first[7:len(first)])

#negative index
second = "Mouse"
print(second[-5:])

#string function (Strings have built-in functions (methods) that we call with a dot) tip: while writing function you have to mention parenthesis()

sen = "my name is Sushank Shahi"
print(sen.endswith("h")) #it checks whether the given string ends with same character

sen =print(sen.capitalize())  # this can be also written as :"print(sen.capitalize()) print(sen) " but output will be : My name is Sushank Shahi , my name is sushank shahi (it happens because the original string is not changed unlike in original code)
print(sen)

sen1 = "This is a python code"
print(sen1.replace("s", "a"))
print(sen1.find("p")) #if you will give the words that are unavailable you will get your output -1 and remember -1 index only applies in slicing
print(sen1.count("i"))

#conditional statement
#if-elif-else

light = "green"
if(light == "red" ):
    print('You are too early to go')#the gap in the beginnning is known as "indentation" which generally refers to proper spacing
elif(light == "yellow"):
    print('Your time to go is arriving')
else:
    print("you can go")

#nesting (if statement under another if statement)

age = 88

if(age>=18):
    if(age>=80):
        print("you cannot drive")
    else:
        print("You can drive")
else :
    print("you cannot drive")