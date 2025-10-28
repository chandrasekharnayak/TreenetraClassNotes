#Flow control

'''
1.conditional:- if, elif, else
2.iterative :- for, while
3.transfer:- break,continue,pass


'''
from sqlalchemy.sql.util import expand_column_list_from_order_by

# if :- if is statement if condition is True, then statement will execute
# else: if the condition will false, then else will execute, but else have no condition
#         it is purely depends on if condition

#elif :- else-if , if condition failed, and some how they have multiple possiability in this case elif used.
#syntax
'''
if condition:
    statement/expression/logic
'''

'''num1 = int(input('Enter a number:-'))
num2 = int(input('Enter a number:-'))

if num1>num2:
    print(num1,'is the biggest number')
else:
    print(num2,'is the biggest number')'''

'''
fd_year = eval(input('Enter a year??'))

if fd_year>=5:
    print('provide 10% int')
elif fd_year>=4 and fd_year<5:
    print('provide 8% int')
elif fd_year>=3 and fd_year<4:
    print('provide 6% int')
elif fd_year>=2 and fd_year<3:
    print('provide 4% int')
else:
    print('provide nothing')'''


'''num1 = int(input('Enter a number:-'))
num2 = int(input('Enter a number:-'))
num3 = int(input('Enter a number:-'))

if num1>num2 and num1>num3:
    print(num1,'is biggest number')
elif num2>num3:
    print(num2,'is biggest number')
else:
    print(num3,'is biggest number')'''


'''num1 = int(input('Enter a number:-'))

if num1%2==0:
    print(num1,'is even')
else:
    print(num1,'is odd')'''

'''num1 = int(input('Enter a number:-'))

if num1%3==0 and num1%5==0:
    print(num1,'is perfect')
else:
    print(num1,'is imperfect')'''

st = 'i love india'

if 'india' in st:
    print('pefetct')
else:
    print('imperfect')
