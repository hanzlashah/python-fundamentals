

# python file handling 
# file harddist ma store hoti ha 

# f=open('./data.txt','r')
# print(f.readline())
# print(f.readline())
# print(f.readline())

# f.close()
# This is 
#  a dummy data.
#  We're learning File handling in python 
# PS C:\Users\Zain com\Desktop\python basics> 

# using for loop 
# for line in f:
#     print(line)
# f.close()   
 
# This is 
#  a dummy data.
#  We're learning File handling in python
#  Let's learn python 

#-------------------------
# how to access file in folder 
with open('./data/data.txt') as f :
# open return kerta ha file object so si lia alias day dia 'f' and not required close statement 
    #   for line in f:
    #     print(line)

#  This is 
#  a dummy data.
#  We're learning File handling in python 
#  Let's learn python       
#    print(f.read()) # whole file read
#  This is 
#  a dummy data.
#  We're learning File handling in python 
#  Let's learn python
    # print(f.read(13)) #read 13 character
#  This is 
#  a d
    # print(f.read(13)) # f maintain cursor when you read first 10 then move then character after read ten then read next ten characters 
#     ummy data.

#  W
#--------------------------
#   print(f.read(13)) 
#   f.seek(0) #it is used to cursor move ,after read then cursor hold or move in zero index
#   print(f.read(13)) 
#   This is 
#  a d

# This is
#  a d
  print(f.read(13)) 
  f.seek(20) #it is used to cursor move ,after read then cursor hold or move in 20 index
  print(f.read(13)) 
#   This is 
#  a d


# ata.
#  We're l
