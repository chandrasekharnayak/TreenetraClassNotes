# # from werkzeug.serving import connection_dropped_errors
# #
# # try:
# #     Risky code
# #
# # except:
# #     Handel the exception based on exception name
# #
# # finally:
# #     unrisky code
# #
# # #db coonection
# #
# # try :
# #     db connection_dropped_errors
# #
# #
# # except:
# #
# # finally:
# #     connect_break
# from TREENETRACLASSNOTES.TREENETRA_AT_15.Selenium.wait.explicit_wait import click_became_a_seller
#
# #
#
# try:
#     li = []
#     data1 = eval(input('Enter a number1:-'))
#     data2 = eval(input('Enter a number2:-'))
#     res = data1/data2
#     li.add(res)
#
# except ZeroDivisionError as msg:
#     print('not possiable divided with zero, please provide a non-zero number')
#     data1 = eval(input('Enter a number1:-'))
#     data2 = eval(input('Enter a number2:-'))
#     res = data1 / data2
#     print(res)
#
#
# except TypeError as msg:
#     print('not use different type data when division is going on')
#
#
# except Exception as msg:
#     print(msg)
#
# all the exception name,
# each exception use case
# custom exception
#
# import builtins
# print(len(dir(builtins)))

# AttributeError:- when we will call, wrong method or function in class.

# li = [10,20,30]
# li.add(40)
# print(li)

#ZeroDivisionError:- when q part should be zero
# print(10/0)


#IndexError
# st = 'vivek'
# st[10]


#KeyError :-

# di = {'Name':'Vivek','Age':24}
# print(di['Salary'])

# import os

# FileNotFoundError

# with open('a.txt','r') as file:
#     var = file.read()

# import csv
#
# with open(r'C:\Users\CHANDRASEKHAR\Desktop\a.csv','a') as file:
#     writer = csv.writer(file)
#     writer.writerow(['Name','Age','Salaru'])

# var = int(input('Entera number:-'))

# 10+'qw'
#
# a = 10
# list(a)

# print(vivek)


import custom_exception
#
# try:
#     custom_exception.register_age(16)
# except custom_exception.AgelimitException as msg:
#     print(msg)

try:
    custom_exception.create_payment_link('ACC103',80)
except (custom_exception.InvlaidAmountException ,custom_exception.BlacklistedAccountException) as msg:
    print(msg)



















