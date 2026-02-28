#dictionary
marks={"Kucchu":34,"Puchhu":45,"Anuj":69}
print(marks) #{'Kucchu': 34, 'Puchhu': 45, 'Anuj': 69}
print(marks['Anuj']) #69
# in dictonary  key any type 

marks_Studend={"Kucchu":34,"Puchhu":45,"Anuj":69,23:56,70:90}
# print(marks_Studend) #{'Kucchu': 34, 'Puchhu': 45, 'Anuj': 69, 23: 56, 70: 90}
# print(marks_Studend[23]) #56 

squares={1:1,3:9,5:25,7:49,9:81}
# for i in squares:
#     print(squares[i])
    
# 1
# 9
# 25
# 49
# 81    
# for i in squares:
#     print(i,squares[i])

# 1 1
# 3 9
# 5 25
# 7 49
# 9 81    
my_dict={'name':'Jack','Age':26}
print(my_dict) #{'name': 'Jack', 'Age': 26}
my_dict['Age']=29 #update the dictionary value
print(my_dict)  #{'name': 'Jack', 'Age': 29}