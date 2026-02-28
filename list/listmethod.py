

# append method is used to add element into end of the list 
a=[1,2,3]
# print(a) #[1, 2, 3]
a.append(4)
# print(a) #[1, 2, 3, 4]
# a[4]=5 #IndexError: list assignment index out of range : because the list index is not present in the real list

a.insert(1,0.5)
# print(a) #[1, 0.5, 2, 3, 4] : first index per 0.5 replace ho gaya ga aur remaining  element will me move next index

a.insert(3,"Hanzla")
# print(a) #[1, 0.5, 2, 'Hanzla', 3, 4]

b=[9,4,5,8,3,7,2,1]
b.sort()
# print(b) #[1, 2, 3, 4, 5, 7, 8, 9]
name=["Rahul","Hanzla","Talha","Abdullah"]
name.sort()
# print(name) #['Abdullah', 'Hanzla', 'Rahul', 'Talha']

e=[6,4,2,1,4,6,7,8,9]
n=e.pop()#it give last index remove in list
print(n) #9
m=e.pop(0)#it give first index remove in list
print(m) # 6
e.clear()
print(e) #[] : list co clear ker dia 

fruits=["Banana","Apple","Kiwi","Kiwi","Kiwi","Kiwi"]
print(fruits.index("Kiwi")) #2 : second index per present ha
# fruits.reverse()
# print(fruits) #['Kiwi', 'Kiwi', 'Kiwi', 'Kiwi', 'Apple', 'Banana']
# print(fruits.count("Kiwi")) #4 : four time present in the list
# print(fruits.index("Kiwi")) #0

