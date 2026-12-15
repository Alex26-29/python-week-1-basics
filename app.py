# print("this thing finally works") # prints output
# print("Alexander Guzman") # prints output
# # Variable -- A container for a value (string, integer, float, boolean)
# #   A variable behaves as if it was the value it contains
# name = input("what is your name ?") # this asks for a string imput/ a word /string of characters input.
# print("my first name is " + name) # the plus sign means im adding a variable into the sentence.
# last_name = input("what is your last name")
# my_last_name = "Guzman" # a string variable
# # a string variable is identified by "" quotation marks.
# # a string variable is surrounded by double quotation "" or single quotations.
# # whichever one you use must be consistent
# print("my first name is " + name + " and my last name is " + last_name)
# # number variables -- integers, floats
# #integer - whole number 1,2,3,4,5
# #float is decimal 3.1415
# prompt = int(input("what is your age? "))
# age = 24
# print(f'my age is {age}')
# # print("my age is" + str(age)) # type conversion is when we convert one type to another.
# #boolean types
# # true or false
# sunnyOutside = True #/or false
# classicInSession = True # / or False
# prompt1 = input("is class in session?")
# prompt2 = input("Is it sunny outside?")
# print(f'class is in session {classInSession}')
# print(f'sunny outside? {sunnyOutside}')
# #float
# prompt3 = input("What are the price of Bulls Tickets? ")
# bullstickets= 300.00 
# print(f'the price of Bulls Tickets is ${bullstickets:.2f}')

#### if and else statements
# isStudent = True # boolean statement
# print(f'the student is present{isStudent}')
# #f statement
# isSnowing = True
# print(f'is it snowing? {isSnowing}')

# isStudent = bool(input("are you a student? "))
# if isStudent == True:
#     print("I am a student")
# else:
#     print("I am not a student" + str(isStudent))
# length = int(input("what is the length? "))
# width = int(input("what is the width?"))
# area = length * width
# print(f'the area is {area}')
# firstNum =1
# secondNum = 2
# thirdNum = 3
# #addition
# print(firstNum + secondNum)
# #subtraction
# print(firstNum - secondNum)
# #multiplication
# print(firstNum * thirdNum)
# # division
# print(firstNum / thirdNum)
# # modulus means remainder of number
# print(secondNum % firstNum)

# ask for all of these
item = input("what is the item? ")
price = float(input("what is the price? "))
quantity = int(input("what is the quantity? "))
total = price * quantity
print(f'the total cost of {quantity} {item}(s) is ${total:.2f}')
# git add .
# git commit -m "added item, price, quantity, and total cost"