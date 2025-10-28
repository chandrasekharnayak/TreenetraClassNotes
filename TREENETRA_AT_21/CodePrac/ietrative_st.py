'''
collectational iteration(for)
conditional iteration (while)


'''
from multiprocessing.spawn import set_executable

from cryptography.x509 import RFC822Name

'''li = [10,11,56,78,91,34,21,678,89,24,35,41]

even_li = []
odd_li = []
for var in li:
    if var%2==0:
        even_li.append(var)
    else:
        odd_li.append(var)


print(even_li)
print(odd_li)'''



'''
li = [8,9,15,25,35,6,5,27,12]

li_2 = []
li_3 = []
li_5 = []

for i in li:
    if i%2==0:
        li_2.append(i)
    if i%3==0:
        li_3.append(i)
    if i%5==0:
        li_5.append(i)

print(li_2)
print(li_3)
print(li_5)
'''

# for loop use in string?

# st = 'TREENETRA'
#
# for i in st:
#     print(i)


#want to reverse a string without using any inbuild function?

'''st = 'TREENETRA'
# print(st[::-1])

st1 = ''

for i in st:
    st1 = i+st1
print(st1)'''


#count the repeated char in a string

st = 'TREENETRA'
# T2
# R2
# E3
'''
char_count = {}

for i in st:
    if i in char_count:
        char_count[i]+=1
    else:
        char_count[i]=1

print(char_count)

for key,value in char_count.items():
    if value>1:
        print(key,value)'''


#want to count the length of string without using inbuilt function.

'''st = 'TREENETRA'
count = 0
for i in st:
    count+=1

print(count)'''


#in string some integer is their, sum all the int.

# st = 'Bhu1sw5ar61in8di53'
# # 1+5+6+1+8+5+3
#
# sum = 0
# for i in st:
#     if i.isdigit():
#         sum = sum+int(i)
# print(sum)


#have a string, please seggreate all upper and lower case in a list.

'''st = 'Bhu1sw5ar61in8di53'

upper = []
lower = []

for i in st:
    if i.isupper():
        upper.append(i)
    elif i.islower():
        lower.append(i)

print(upper)
print(lower)
'''


#count vowels in a string
'''
st = 'TREENETRA EDUCATION'

vowels = ['A','E','I','O','U','a''e','i','o','u']

vowel_count = 0

for i in st:
    if i in vowels:
        vowel_count+=1

print(vowel_count)'''

#each vowel count
'''st = 'TREENETRA EDUCATION'
'E4A2U1I1O1'

vowels = ['A','E','I','O','U','a''e','i','o','u']

empty_st = ''
for i in vowels:
    count_vowel = st.count(i)
    if count_vowel>0:
        empty_st = empty_st+i+str(count_vowel)

print(empty_st)'''

#have string i want add add every 5th position $

'''st = 'TREENETRA EDUCATION'

# 'TREEN$TRA $EDUCA$TION'

new_st = ''
n = len(st)

for i in range(n):
    if i==0:
        new_st = new_st+st[i]
    elif i%5==0:
        new_st = new_st+'$'
    else:
        new_st=new_st+st[i]
print(new_st)'''


#list used in for loop.

'''li = [10,20,10,20,30,40,30,40,50,60,10]

#create a empty list and add only the element single time.

emp_li = []

for i in li:
    if i not in emp_li:
        emp_li.append(i)

print(emp_li)'''

# li = [10,20,10,20,30,40,30,10]
#
#
#
# for i in range(len(li)):
#     for j in range(len(li)-1,i,-1):
#         if li[i]==li[j]:
#             li.pop(j)
#
# print(li)


# how to use nested for loop?

# range():- is use to generating the sequenece of number
# syntax

# range(start,end+1,steps)

# for i in range(1,10,3):
#     print(i)

# for i in range(5):
#     for j in range(2):
#         print(i,j)


# li = [10,20,30]
#
# n = len(li)
#
# for i in range(n):
#     print(li[i],i)


# for i in range(3):
#     for j in range(2):
#         for k in range(2)
#
#
# 000
# 001
# 010
# 011
#
# 100
# 101
# 110
# 111
#
# 200
# 201
# 210
# 211









'''li = [10,20,10,20,30,30,40,10,20]

for i in range(len(li)):
    for j in range(len(li)-1,i,-1):
        if li[i]==li[j]:
            li.pop(j)
print(li)'''


#sort the list

# li = [90,89,34,56,78,6,10]
# op = [6,10,34,56,78,89,90]

# for i in range(len(li)):
#     for j in range(i+1,len(li)):
#         if li[i]>li[j]:
#             li[i],li[j]=li[j],li[i]
#
# print(li)

#reverse a list
'''for i in range(len(li)):
    for j in range(i+1,len(li)):
        if li[i]>li[j]:
            li[i],li[j]=li[j],li[i]

print(li)
'''


#how the fetch the max number in a list, without using inbuilt function.

li = [89,76,56,90,65,23,12,78,54,91]
'''
max = float('-inf')
sec_max = float('-inf')
third_max = float('-inf')

for i in li:
    if i>max:
        third_max=sec_max
        sec_max = max
        max = i
    elif max>i>sec_max:
        third_max=sec_max
        sec_max=i

    elif sec_max>i>third_max:
        third_max=i

print(max)
print(sec_max)
print(third_max)'''


#lowest
# li = [89,76,56,90,65,23,12,78,54,91]
# min = float('+inf')
# sec_min = float('+inf')
# third_min = float('+inf')
#
# for i in li:
#     if i<min:
#         third_min=sec_min
#         sec_min = min
#         min = i
#     elif min<i<sec_min:
#         third_min=sec_min
#         sec_min=i
#     elif sec_min<i<third_min:
#         third_min=i
#
# print(min)
# print(sec_min)
# print(third_min)


'''li = [(56,75,34),(23,89,31),(73,23,78),(92,11,10)]

(12,11,10),(23,89,31),(56,75,34),(73,23,78)
(23,89,31),(56,75,34),(73,23,78),(92,11,10)

''''''
2. li = [1,2,3,4,5]

k= ? 1 > [2,3,4,5,1]
k= ? 2 > [3,4 5,1,2]'''
#-----------------------------------------------------------------------

di = {
    'Name':'Atul','Salary':78000,'address':'biman nagar'
}



'''for key,value in di.items():
    print(key,value)'''

# API :- application program interface :- XML,JSON

# app1-output(json)     input-app2--dict
#-----------------------------------------------------
#serilization(python-object conver into json data)
# and deserilization(json data converts in python object)

import json
# print(dir(json))
# loads-- deserlization
# dumps-- seilization

with (open('check.json','r') as file):
    data = file.read()
    python_data = json.loads(data)

    #count the data inside the list
   # ''' total_list_data = 0
   #  for k,v in python_data.items():
   #      if k =='data':
   #          for i in v:
   #              total_list_data+=1
   #  print(total_list_data)'''

    # for k,v in python_data.items():
    #         if k =='data':
    #             for i in v:
    #                 if i['id']==7:
    #                     print(i['first_name'])

    # for k, v in python_data.items():
    #     if k =='data':
    #         for i in v:
    #             if i['id'] in (8,9,10,11):
    #                 print(i['avatar'].split('/')[-1])

    # for k, v in python_data.items():
    #     if k =='data':
    #         for i in v:
    #             email_last_name = i['email'].split('@')[0].split('.')[-1]
    #             last_name = i['last_name']
    #
    #             if email_last_name.lower()==last_name.lower():
    #                 print('correct',i['id'])
    #             else:
    #                 print('incorrect',i['id'])

    # expected_domain = 'reqres.in'
    # for k, v in python_data.items():
    #     if k =='data':
    #         for i in v:
    #             actual_domain = i['email'].split('@')[-1]
    #             if expected_domain == actual_domain:
    #                 print('correct',i['id'])
    #             else:
    #                 print('Incorrect',i['id'],i['email'])

    # for k,v in python_data.items():
    #     if k=='data':
    #         for i in v:
    #             if i['id']%2!=0:
    #                 i.setdefault('Manager','A')
    #             else:
    #                 i.setdefault('Manager','B')
    #             print(i)

    for i in python_data['data']:
        if i['id']%2!=0:
            i.update({'manager':'A'})
        else:
            i.update({'manager':'B'})
        print(i)













