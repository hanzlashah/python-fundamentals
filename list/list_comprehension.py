# list_comprehension 
a=[x for x in range(10)]
# print(a) #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

y=[x for x in range(30) if x%2==0] 
# print(y) #[0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28]
z=[x for x in range(30) if x%2==1] 
# print(z) #[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29]

b=[3**i for i in range(10)]
print(b) #[1, 3, 9, 27, 81, 243, 729, 2187, 6561, 19683]


