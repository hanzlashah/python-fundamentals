
# varible ma type define nahi kertan .
name="Hanzla"
name=233 
# print(name) #233
my_list=[1,2,3,'Hanzla']
# print(my_list) #[1, 2, 3, 'Hanzla']

fruits=["Apple","Guava","Papaya"]
# print(fruits) #['Apple', 'Guava', 'Papaya']
# print(fruits[0]) #Apple
# print(fruits[5])  #IndexError: list index out of range
# print(fruits[-1]) #Papaya

numbers=[0,1,2,3,4,5,6,7,8,9,10]
# print(numbers) #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(numbers[2:6]) #[2, 3, 4, 5]
# print(numbers[::-1]) #[10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
# print(numbers[-1:0:-2]) #[10, 8, 6, 4, 2]
# list is mutable : it means list element can be changes
print(fruits) #['Apple', 'Guava', 'Papaya']
fruits[0]="Banana"
print(fruits) #['Banana', 'Guava', 'Papaya']
del fruits[0] #zero index is delete
print(fruits) #['Guava', 'Papaya']
# del fruits # whole list is delete 

# print(fruits) #NameError: name 'fruits' is not defined
