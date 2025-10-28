#AttributeError
'''
when we will call a method, these method is not avl in the class. Known as AttributeError.

'''


'''class A:
    def f1(self):
        pass
    def f2(self):
        pass

obj = A
obj.f3()

li = []

li.append()
'''

#ArithmeticError :-ZeroDivisionError
'''when we will divied any number both int and float, with 0. then Python Raise ZeroDivisionError'''
# print(10/0)

# NameError

'''print(b)
class A:
    pass

obj = a'''


# IndexError:- if we will execide the index number more than length of collection or char.

'''li = [10,20,30]
print(li[3])'''

# KeyError:- when in a dict, if the key is not present and we will to access , In the python
# Raise a error, KeyError

'''di = {'Name':'Chandra','Age':28}
print(di['Salary'])'''

#OS :- in operating system , File or directory or any proccesor issues mean OSError

# FileNotFoundError
'''When we will handel a file in read mode. but file is not in the path.'''

'''var = open('A.txt','r')
data = var.read()
print(data)'''

# TypeError:-

'''
when as program we will deal the some non-possiable data type collberation, in that
TypeError Happens/

When in function parameter and arguments count is not same
'''

# 2+'3'

'''def f1(a):
    pass

f1()'''

# ValueError:-

'''when we will try convert, non-convient data type convertion , ValueError is Happen.'''

# a = int(input('Enter a number:-'))

#how to raise a error
#how to handel a error
#how to create the custom exception

'''
try :- In Try block, we will write the risky code,

except :-In except block, we will handel all the exception.


finally:- Here we will write all the non-risky


else:- if error is not their it will provide some alternative.


'''

'''try:
    num1 = int(input('Enter a number1:-'))
    num2 = eval(input('Enter a number2'))

    div = num1/num2

    print(div)

except (ZeroDivisionError,ValueError) as msg:
    print('Please provide the currect num:-',msg)

except Exception as msg:
    print(msg)'''


# Handel File with Exception

'''try:
    with open('exception','r') as file:
        data = file.read()
        print(data)
        
except (FileNotFoundError,PermissionError) as msg:
    print(msg)

finally:
    file.close()'''



'''def fib_num(num):
    if num<0:
        raise ValueError("Number must be more than 0")

    fib = [0,1]
    for i in range(num):
        n = fib[-1]+fib[-2]
        fib.append(n)

    return fib

res = fib_num(10)
print(res)'''


'''def is_prime(num):

    try:
        if num<=1:
            return False

        if num==2:
            return True

        if num%2==0:
            return False

        for i in range(3,(num//2)+1,2):
            if num%i==0:
                return False

        return True

    except ValueError as msg:
        print(f"Invalid Value",msg)

    except Exception as msg:
        print(msg)
print(is_prime(-1))

'''


#Custom Exception

class InvalidAgeError(Exception):
    def __init__(self,age,messgae="Age must be between 0 to 120"):
        self.age = age
        self.message = messgae
        super().__init__(f"{messgae},you entered :{age}")

def validate_age(age):
    if age<0 or age>120:
        raise InvalidAgeError(age)
    else:
        print(f"Age :- {age} is valid")

ages = [25,-8,150,80]

for i in ages:
    try:
        validate_age(i)
    except InvalidAgeError as msg:
        print(msg)














