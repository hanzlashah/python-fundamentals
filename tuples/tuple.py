s="Hanzla"
# s[0]='C' #TypeError: 'str' object does not support item assignment : string is immmutable 

a=['H','a','n','z','l','a']
a[0]='S'
print(a) #['S', 'a', 'n', 'z', 'l', 'a']
# list ma change ho sakta ha because list mutable 
 
#  tuple are immutable 
f=('H','a','n','z','l','a')
print(f) #('H', 'a', 'n', 'z', 'l', 'a')
f[0]="S" #TypeError: 'tuple' object does not support item assignment
# because tuple are immutabe : it can not be change 
# list ma square backet use hota ha 
# tuple ma pranthesis use hota ha 
# slice , funciton both will be same 
