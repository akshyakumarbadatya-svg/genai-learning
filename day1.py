print("Excited to be on my Gen-ai learning Journey ☺️🎉")

# print is used to display what inside the parethesis follwed by 
# single quote
# double quote
# tripple quote
"""
 syntax : print(*value,sep="/str",end="/str")

 * is the unpacking opearators it is just shrotcut to unpack a list /tuple 
 and print everything separately 

sep is useless alone it needs item to separate

end controls what comes after everything is printed with in a same line
by default print() print next line

 """
# values = (12,12,23,23,232)
# print(*values)          #print everything separately 
# print(*values,sep=" -") #12 -12 -23 -23 -232 
# print(*values,sep="_",end=" ") 

# print returns none
# its only for showing things and also work as a calculator

# this is comment
'''this is a multiline comment and we can call unused string '''


''' datatypes in python
1.primitive/primary datatype
# int - 1,2,3,4
# float - 1.2,3.4,5.5 
# str - "gen-ai","learning"
# boolean -True,False
2.Non-Primitive datatype
# list - [12,"Akshya",12.3,True,None]
# tuple - (12,"kumar",12.3,False) or 21,12.2,True
# dictionary - {key : value}
# set  - {unique,elements}
'''
# name = input("Enter your name : ")

# input is used to take input from the user while the progrma running 
# Anything the user type is captured as a string ,even if they type numbers

# print(f"{name} welcome to pyhton ")

# typecasting

# 1.implicit typecasting
# Integer = 12
# Float = 12.5
# print(Integer + Float)

# 2.explicit typecasting
# str1 = '1'
# number = int(str1) #1
# print(number)

''' ? coneversion of the datatype --''' 

# any primitive datatype can convert into str 
# int only int ,other datatype ValueError
# int - float,float - float other datatype ValueError
# complex -onlyy complex and str other datatype ValueError
# str - only str other datatype ValueError


# opearators

# 1.arithematic operator      +,-,*,//,/,%,**

# print(120+109)
# print(120-109)
# print(120*109)
# print(120//109)
# print(5**3)
# print(120%109)
# print(120/109)

# print(12+"str") #TypeError
# print(12.5 + "str") #TypeError
# print(3+2j + 'str') #TypeError
# print('str ' + 22)   #TE
# print('str ' - 22)   #TE
# print('str' * 22)   no error

# 2. comparision Opearator     ==,!=,<,><=,>=

# print(12==13)
# print(133!=13)
# print(133<=239)
# print(133<239)
# print(133>=239)
# print(123>100)

# 3. Logical Operator   and ,or ,not

# age = int(input("Enter age : "))
# print(age < 18 and age == 18)
# print(12 == 12 or 12 <= 12 )  
# print(12 == 12 not 12 <= 12)  

# 4.Bitwise Operator   &,|,^,<<,>>,~

# print(1 & 2)
# print(22 | 11)
# print(22 ^ 11)
# print(22 << 11)
# print(22 >> 11)
# print(~11)


"""
5. Assignment / shorthand operator    +=,-=,<=,>=,*=,//=,%=,/=,**=,<<=,>>=,|=,$=

while assigning value we can use as well as we can update (+=,*=) or decrease (-=) etc..
"""

'''Special opearator  
1.Membership Operator       in,not in

name = 'rajj','rohit'
# for i in name:
#     if 'rajj' in name:
#         print("Yes")
#         break

# for i in name:
#     if 'rajj' not in name:
        # print("Yes,You are Right ") # it prints nothingg... beacause condition false 

2.Identity (it checks the exact memory location)       

is,is not

# number = 1
# number2 = 2
# print(number is number2)
# print(number is not number2)

3.slicing indentation (we use during listslicing and tuple slicing)       :
4.dot                       @(decorator) 

'''

# Pratice Programmes
# n = 10 

# print(n*(n+1)//2)

# sum = 0
# for i in range(1,n+1):
#     sum += i
# print(sum)


# celcius= int(input("Enter Celcius : "))
# farneheit = celcius * 5//9 + 32
# print(farneheit)



