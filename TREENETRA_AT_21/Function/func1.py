#Functions or Methods
'''
function is a wrap of code, where we will write our logic.when logic is required
we will call that function name, function will impliment instanlly.

there are two types of  function

1.inbuilt function
    when python can install in system, on that python provides some inbuilt logic with
    function name, those are known as inbuilt function.
    print(),id(),type(),eval,input(),instance(),len() etc...

2.user define:- end-user or programmer, to call the logic muktipletime, they the logic inside
            a function, those are kmown as user define function.


what is syntax of user define function??

function_name should be snake casing:- all lower char, _ separate the words and use the digit based on requirement.

def function_name():
    logic
    return data

we can call a function, after that the function will execute.

function_name()


parenthesis :- in the parentheisis we will provide the parameter, parameter looks like a variables,
            its store the data , based the logic implementation , it will use.


def function_name(parameter1,paremtere2,para....):


function_name(arg1,arg2,arg3....)


the time of call a function, parameter count and argument count must be same.
'''


# def wish():
#     return 'Hi Good morning'
#
# print(wish())
# print(wish())
# print(wish())

'''def wish(name):
    return f'Hi {name} good morning'

print(wish('jyoti'))
print(wish())'''


'''def add(a,b):
    return a+b

print(add(10,20,30))'''

#number is pallindrom
'''def is_pallindrom(num):
    if str(num)==str(num)[::-1]:
        return 'Pallindrom'
    else:
        return 'Not a pallindrom'

print(is_pallindrom(101))'''

'''def math_operation(a,b):
    add = a+b
    sub = a-b
    mul = a*b
    div = a/b
    return add,sub,mul,div


print(math_operation(10,2))'''

#write a function, which is return fib serires
# 0 1 1 2 3 5 8 13 21 34 55...

'''def fib_serires(num):
    fib = [0,1]
    for i in range(num-1):
        ele = fib[-1]+fib[-2]
        fib.append(ele)
    return fib

print(fib_serires(20))'''


#write a function for factorial number.
# 5 = 5*4*3*2*1 = 120
# 10 = 9*8*7*6*5*4*3*2*1 =

'''def fact(num):#5

    fact_val = 1
    while num>=1:
        fact_val = fact_val*num
        num = num-1
    return fact_val

print(fact(5))'''


#write function and check the two string anagram or not??

'''def is_anagram(str1,str2):
    if len(str1)==len(str2):
        count_str1 = {}
        count_str2 = {}

        for i in str1:
            if i in count_str1:
                count_str1[i]+=1
            else:
                count_str1[i]=1

        for i in str2:
            if i in count_str2:
                count_str2[i]+=1
            else:
                count_str2[i]=1

        if count_str1 == count_str2:
            return 'Anagram'
        else:
            return 'not a anagram'

    else:
        return 'Not a anagram'

print(is_anagram('race','care'))
'''

#1write a function check the number pallindrom or not , without using str, use while loop.
#2write a function for a bank account debit and credit,
'''bank name, account no, account holder num, cuurent amount 100rs.
    
    credit :- 1000, and show the current balance :- 1100
    debit :- 50 and show the current balance :- 50
    
    
    return account no , holder name and current balance'''

#3write function sort a list, without using inbuilt function

#4write function , return max, 2nd max, and 3rd of a list.

#typed of arguments?

# def function_name(paramter1):#  parameter
#     logic
#
#
#
# function_name(arguments)# arguments

'''
there are 4 types arguments 
1.positional:-
 check number of parameter count and number arguments count must be same,
 and first parameter should ne hit on first arguments, and same process is going on
  next parameters.

2.keyword:- 
keyword arguments provide the parameter name like a variable ,when we will call that function
and provide the data, but if you wants to use postional with keyword, postional arguments not follow the 
keyword arguments.
        
3.default:- when we will call function , in that to steup the bydefault value, we will provide
        some value inside the parameter.
        
4.varibale length of arguments
    *args
    **kwargs

'''
'''
def add(a,b):
    res = a+b
    return res

res1 = add(10,20)
print(res1)

res2 = add(100,200)
print(res2)'''


#keyword
'''def sub(a,b,c,d,e,f):
    res = a-b-c-d-e-f
    return res

res1 = sub(20,c=30,d=50,b=32,f=20,e=20)
print(res1)'''

#default

'''def wish(name='Uncle'):
    return f"hi {name} please welcome"

print(wish('Mohanty uncle'))
print(wish())'''

#args

'''def f1(*args):
    # print(args)
    # print(type(args))

    sum = 0
    for i in args:
        sum = sum+i
    return sum

print(f1(1,2,7,8,9,0,8,9,89,89))'''

#**kwargs

'''def f1(**kwrags):
    print(kwrags)
    print(type(kwrags))

f1(name='sankar',salary=70000,dept='IT')'''


'''def calculator():
    res = None
    first_number = eval(input('Enter your first number:-'))

    while True:
        sec_num = eval(input('Enter your sec number:-'))
        input_ope = input('Enter number symbol for operation like +,-,*,/:-,exit')

        if input_ope == '+':
            if res == None:
                res = first_number +sec_num
                print(res)
            else:
                res = res + sec_num
                print(res)
        elif input_ope == '-':
            if res == None:
                res= first_number-sec_num
                print(res)
            else:
                res = res-sec_num
                print(res)
        elif input_ope == '*':
            if res == None:
                res= first_number*sec_num
                print(res)
            else:
                res = res*sec_num
                print(res)
        elif input_ope == '/':
            if res == None:
                res= first_number/sec_num
                print(res)
            else:
                res = res/sec_num
                print(res)
        elif input_ope == 'exit':
            break

        else:
            print('Invalid operation')

    return res

print(calculator())
'''

'''li = [1,2,3,4,5,6]
li2 = ['A','B','C','D']

# var = dict(zip(li,li2))
# print(var)

di = {}
for i in range(len(li)):
    if len(li2)>=i+1:
        di[li[i]]=li2[i]
print(di)'''


# {1:'A',2:'B',3:'C'}

#types of variables.
'''there are two types of variables

1.Global variable:- outside of fucntion , which variable we will declare its know as global variable.
global variable is access from both outside and inside the function .

2.Local Variable:- declare inside the function, and its use in inside the function only.
'''
'''a = 10#global
print('outside :-',a)
def f1():
    global b
    b = 20
    print('inside',b)
    print('inside :-',a)
f1()

print('outside:-',b)'''


#note :- convert local variable to global variable , using the global keyword


#what is ananonymous functio  or lambda function.
'''
 when a function have no name, we will call that function without any name know as anonymous
 function,
 python have a keyword , name is lambda , lambda use as a anonymous function, it is a single line code,.
 
 coz of code optimization , we will use lambda
 
 '''

'''def f1(a,b):
    res =a+b
    return res


f1(10,30)'''

# syntax:-

# lambda parameter:expression/logic

'''var = lambda a,b:a+b
print(var(10,20))'''

#num is pallindrom or not.

'''var = lambda num : str(num)==str(num)[::-1]
print(var('qwe'))'''

'''list comprehesion:- 
is a single code, in a squre bracker we will iterate and generate the data,
 store inside the list, coz of code optimization'''
# syntax:
# [result for var in collection]
# li = [i for i in range(1,11)]
# print(li)

# li = [10,89.90,'er',56,'34']

# var= [i for i in li if isinstance(i,int)]
# print(var)

#filter,map, reduce

'''
filter :- based the condition , it will filter the collection.

syntax:-
filter(function_name,collection)

'''


li = [1,4,6,89,54,23,67,32,12,90]

'''def f1(li):
    new_li = []
    for i in li:
        if i%2==0:
            new_li.append(i)

    return new_li

print(f1(li))
'''
'''var = list(filter(lambda num:num%2==0 ,li))
print(var)'''


'''
map :- based on condition it will modify the all collection element.

syntax :- map(function_name,collection)


'''

'''salary = [100000,120000,70000,60000,92000]

var = list(map(lambda num:num+10000,salary))
print(var)'''

'''for i in range(len(salary)):
    salary[i]= salary[i]+10000

print(salary)'''

'''reduce'''

'''from functools import reduce

li = [10,20,30]

var = reduce(lambda a,b:a+b,li)
print(var)'''


# li = [10,20,'qwe',90,78,'uiu','rtr',45,'bnb','ki','kh']
#
# op =['auiu','artr','abnb']


#Nested function:-

# def outer_fuction():
#     print('outer function is execute')
#     def inner_function():
#         print('inner function is execute')
#
#     inner_function()
#     print('inner function completed')
#
# # outer_fuction()
# # print('outer function completed')


#have function check list of odds,
# li = [110,212,898,153,434,767,989]
# def check_odd(li):
#
#     odds = []
#     for i in li:
#         if i%2!=0:
#             odds.append(i)
#
#     def check_pllindrom(odds):
#         pallindrom = []
#         for i in odds:
#             if str(i)==str(i)[::-1]:
#                 pallindrom.append(i)
#         return pallindrom
#
#     def check_armstrong(odds):
#         armstrong = []
#         for i in odds:
#             int_len = len(str(i))
#             sum = 0
#             for j in str(i):
#                 sum = sum+int(j)**int_len
#
#             if sum == i:
#                 armstrong.append(i)
#         return armstrong
#
#     return check_armstrong(odds),check_pllindrom(odds)
#
#
#
#
# print(check_odd(li))

#armstrong


#write nested function generate the number 100 to 1000., inside that function write
#a nseted function whoes check how many armstrong are their, return all armstrong in a list.


# def generate_number():
#     nums = []
#
#     for i in range(100,1001):
#         nums.append(i)
#
#     def is_armstrong(nums):
#         arms = []
#         for i in nums:
#             len_int = len(str(i))
#             sum = 0
#             for j in str(i):
#                 sum = sum+int(j)**len_int
#             if i == sum:
#                 arms.append(i)
#
#         return arms
#
#     return is_armstrong(nums)
#
# print(generate_number())

#what is decorator?
#decorater is function, its taking another function as a parameter, modify the existing function
# functionality and return extensive function

#inside a decorater will write a another function , for new logic added


'''def decore(cal):
    def wrapper(a,b):
        sub = a-b
        return sub,cal(a,b)
    return wrapper


@decore
def cal(a,b):
    add = a+b
    return add

print(cal(10,20))'''

#write decorater, bank have some balance 10,000.
'''
2 years FD :- 5%
those are fix more than 2 years -- 7%

those are fix more than 5 years -- 9%
'''
#decorater chaining

'''def decore_more_tha_5_years(fd_func):
    def wrapper(balance,year):
        return_balance = None
        if year >=5:
            return_balance = balance + balance * 0.09
        return f'balance of 5 years :-{return_balance}', fd_func(balance, year)

    return wrapper


def decore_more_than_2_years(fd_func):
    def wrapper(balance,year):
        return_balance = None
        if year>2 and year<5:
            return_balance = balance+balance*0.07
        return f'balance of more than 2 yaers:- {return_balance}',fd_func(balance,year)
    return wrapper

@decore_more_tha_5_years
@decore_more_than_2_years
def fd_func(balance,year):
    return_balance = None
    if year<=2:
        return_balance = balance+balance*0.05
    return f'balance of 2 yaers:- {return_balance}'

print(fd_func(10000,4))'''

# def decore3(cal):
#     def wrapper1(a,b):
#         div = a/b
#         return div,cal(a,b)
#     return wrapper1
#
#
# def decore2(cal):
#     def wrapper(a,b):
#         mul = a*b
#         return mul, cal(a,b)
#     return wrapper
#
#
# def decore1(cal):
#     def wrapper(a,b):
#         sub = a-b
#         return sub, cal(a,b)
#     return wrapper

# @decore3
# @decore2
# @decore1
# def cal(a,b):
#     add = a+b
#     return add
#
# var = cal(20,10)
#
# def flatten_list(li):
#     new_li = []
#     for i in li:
#         if type(i)==tuple:
#             new_li.extend(flatten_list(i))
#         else:
#             new_li.append(i)
#     return new_li
#
# print(flatten_list(var))



# li = [10,20,[30,[40,[70,[80,[90,100],[40,50]]]]]]

# li = [10,20,[30,40]]

# op = [10,20,30,40,40,50]

# def flatten_list(li):
#     new_li = []
#     for i in li:
#         if type(i)==list:
#             new_li.extend(flatten_list(i))
#         else:
#             new_li.append(i)
#     return new_li
#
# print(flatten_list(li))


#recursion :- recusive function:- function call its self nth number of time

# def print_1_to_10(n):
#     if n>10:
#         return
#     print(n)
#     print_1_to_10(n+1)
#
#
# print_1_to_10(1)


# li = [10,20,30,40]
# def f1(n=0):
#     len_of_list = len(li)
#     if n<len_of_list:
#         print(li[n])
#     f1(n+1)
#
# f1()


# def factorila(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorila(n-1)
#
# print(factorila(5))

#generator :-

heterogeneous_list = []

# Add 25 integers
heterogeneous_list.extend(range(1, 26))

# Add 25 floats
heterogeneous_list.extend([x * 0.5 for x in range(1, 26)])

# Add 20 strings
heterogeneous_list.extend([f"str_{i}" for i in range(1, 21)])

# Add 10 booleans (alternating True/False)
heterogeneous_list.extend([True, False] * 5)

# Add 10 lists
heterogeneous_list.extend([[i, i+1, i+2] for i in range(10)])

# Add 5 tuples
heterogeneous_list.extend([(i, i+1) for i in range(5)])

# Add 5 dictionaries
heterogeneous_list.extend([{f"key_{i}": i} for i in range(5)])

# Add 5 None values
heterogeneous_list.extend([None] * 5)

# Add some mixed complex types
heterogeneous_list.extend([
    (1, "a", True),
    {"name": "Alice", "age": 30},
    [3.14, 2.71],
    False,
    "end"
])

# print(f"List length: {len(heterogeneous_list)}")
# print(heterogeneous_list)



def f1(heterogeneous_list):
    for i in heterogeneous_list:
        yield i

var = f1(heterogeneous_list)
for i in range(len(heterogeneous_list)):
    print(next(var))