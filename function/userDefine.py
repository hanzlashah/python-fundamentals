# user define function 

# def greet():
#     print("Good Morning Anuj")

# greet()    #Good Morning Anuj 
# greet()    #Good Morning Anuj 
# greet()    #Good Morning Anuj 
# greet()    #Good Morning Anuj 

#-------------
# num1 and num2 are parameters
def add(num1, num2):
    return num1 + num2

# 4 and 3 are arguments
result = add(4, 3)
# print(result) #7



def greet(name):
    print("Good Morning",name)

# greet('Ali')    #Good Morning Ali
# greet('Rahul')    #Good Morning Rahul 
# greet('dawood')    #Good Morning dawood
# greet('hanzla')    #Good Morning hanzla



# def greet(name,dish):
#     print("Good Morning",name)
#     print("Please eat",dish)
# greet('Ali','Pasta')     
# # Good Morning Ali
# # Please eat Pasta



def greet(name,dish='Pasta'):
    print("Good Morning",name)
    print("Please eat",dish)
greet('Ali')      #if one argument is missing the function definition you asssign any value
# Good Morning Ali
# Please eat Pasta

