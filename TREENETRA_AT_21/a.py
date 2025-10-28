#shallow copy:- object by value
'''
if create a copy of main object.
if old object was modified .
due to same location new object automatically modified


'''
from pandas.core.ops import arithmetic_op

'''li = [[10,20],[30,40]]

import copy

var = copy.copy(li)
li[0][0]=100

print(li)
print(var)'''


#deep copy :- object by reference

'''li = [[10,20],[30,40]]

import copy

var = copy.deepcopy(li)
li[0][0]=100

print(li)
print(var)'''


# li = [65,66,68,69,0,1,256]
# by = bytes(li)
# print(by)



#di
# add the new dictionary or key and value pair
'''update and setdeafult'''

di = {'Name':'Akshya','Age':21,'Salary':'80K','Address':'Puri'}
# #pop
# #popitem
# # print(dir(di))
# di.popitem()
# print(di)

# di.pop('Age')
# print(di)

#keys
# print(di.keys())

# print(di.values())

# print(di.items())


# set = {1,2,4}
#
# di = {'Name':'Ajay'}
#
# set.clear()
# di.clear()
#
# print(set)
# print(di)


# what is string

with open(r'C:\Users\CHANDRASEKHAR\Downloads\MB.jpg','rb') as file:
    data = file.read()
    print(data)

#indexing


# st = 'bhubaneswar'

'''
+ve --- left to right (0)
-ve --- right to left (-1)


var[start:end+1:steps]
'''

st = 'python'
# otp

# print(st[-2::-2])


# st = 'i love india'
#
# # adie
# print(st[-1:4:-2])


'''st = 'Ag&io*'
op = 'oi&gA*'''

# upper()
# lower()
# capitalize()
# startwiths()
# endswith()
# count()
# find, index
#
# strip()
# split()


# st = 'abhiman/abhishek/abhilash'
#
# print(st.split('/'))

# li = ['abhiman', 'abhishek', 'abhilash']
#
# print(' '.join(li))

#format or f string
# a = int(input('Enter a data'))
# b = int(input('Enter a data'))
# add = a+b
#
# print(f'two number is added:- {add}')


#Operator

'''1.arithmetic
2.Realational or comparision
3.Logical
4.bitwise
5.assignment 
6.special op
    idenitity 
    memebership 
'''
# arithmetic :- (+,-,*,/,//(floor div),%(modulo), **(expoenent)

# int
# float
# complex
# string
# list
#tuple

# print(10%3)

# print(4**4)


#Relational op (> ,< ,>= , <=, ==, !=(not equal))

# = , == , is
#
#
# #assignment ( =)
#
# var = 10

#logical op

'''
and

or

not

current             res              voltage

and 

T        T         T
T        F         F 
F        T         F
F        F         F

or 
T          T        T
T          F        T
F          T        T
F          F        F

'''
# not is a complimenet :- in forcefully its convert True to False and False to True

#Assignmenet op
    #comound assignment op


# x = 10

# x = x+2
# x+=2
# print(x)

# x = x+y
# y = 2x-3y

#idenitity (is)

# a = 99
# b = 99
#
# print(id(a))
# print(id(b))
#
# print(a is b)

#membership op

# li = [10,20,30,40,50]
#
# print(100  in li)



# st = 'Ag&io*'
#
# letters = [i for i in st if i.isalpha()][::-1]
# print(letters)
#
# sp_letters = [i for i in st if not i.isalpha()]
# # print(sp_letters)
#
# index_with_sp = []
# for i in sp_letters:
#     index_with_sp.append((i,st.index(i)))
#
#
# for i in index_with_sp:
















