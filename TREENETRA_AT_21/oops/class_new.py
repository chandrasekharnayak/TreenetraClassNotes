# from datetime import datetime
# class Students:
#
#     def __init__(self,st_name,st_id,st_scl_name):
#         self.st_name = st_name
#         self.st_id = st_id
#         self.st_scl_name = st_scl_name
#
#     def display(self,date):
#         self.date = date
#         return f"My name is {self.st_name}, and my id is :- {self.st_id}, and am in {self.st_scl_name}, date is {self.date}"
#
#     def close(self):
#         return self.date
#
#
# obj = Students('Rahul',101,'DAV')
#
#
# # 2) Current local datetime (NAIVE — no timezone info)
# now_local = datetime.now()
#
# print(obj.display(now_local))
# print(obj.close())


# class BankAccount:
#
#     def __init__(self,account_holder_name,account_id,balance=1000):
#         self.account_holder_name = account_holder_name
#         self.account_id = account_id
#         self.balance = balance
#
#
#     #Intance method ---->Deposite money
#     def deposite(self,amount):
#         if amount>0:
#             self.balance+=amount
#             print(f"{amount} deposite successfully")
#         else:
#             print("depsoite amount must be greater than 0")
#
#         self.check_balace()
#
#     def withdraw(self,amount):
#         if amount>self.balance:
#             print("Insufficent balance")
#         elif amount<=0:
#             print("Enter a valid number")
#         else:
#             self.balance-=amount
#             print(f"{amount} withdrawn successfully")
#
#         self.check_balace()
#
#
#
#     def check_balace(self):
#         print(f"Avilable balance is :- {self.balance}")
#         return self.balance
#
#
# if __name__ == '__main__':
#     acc_obj = BankAccount("Anil",234100)
#
#     acc_obj.deposite(250)
#     acc_obj.deposite(-90)
#     acc_obj.withdraw(1200)
#     acc_obj.withdraw(1800)
#     acc_obj.check_balace()
#
#


#how many types to declare a instance variable

'''
1.declare in inside the constrctor with using self keyword
2.declare in inside the instnace method with using self keyowrd
3.declare the variable outside of the class, using obj refernece
4.declare inside the classmethod using class name
5.declare inside the staticmethod using class name

'''


'''class A:

    st = 100 # staic variable

    def __init__(self,a,b):
        self.a = a
        self.b = b
        A.st

    def abc(self,c):
        self.c = c
        return A.st

    @classmethod
    def omung(cls):
        return cls.st



obj = A(10,20)
print(obj.omung())'''
# obj.abc(30)
# obj.d = 40
#
# print(obj.__dict__)


#static varibale , local variable


#what is a static variable?
# how to use static varible inside the constrcutor and instnace methdo
# access the staic variable using the class.

#what is static method and what is local varibale

'''class A:

    @staticmethod
    def add(a,b):
        res = a+b
        return res


obj = A
print(obj.add(10,20))'''


#inh, abstrcation, polymerprisim, encapsulation

#oops inh
#single inheritance

#telecom BaseEnity :- Activate ,Deactivate
#Customer-sim-
#super() :- super method is used to call the parent class var, method, and attribute to the child class.

'''
class BaseEntity:
    def __init__(self,id,create_st,update_st,status='Activate'):
        self.id = id
        self.create_st = create_st
        self.update_st = update_st
        self.status = status

    def activate(self):
        self.status = 'activate'
        return self.status

    def deactivate(self):
        self.status = 'inactive'
        return self.status


class Customer(BaseEntity):
    def __init__(self,id,name,address,create_st,update_st):
        super().__init__(id,create_st,update_st)
        self.name = name
        self.address = address

    def is_activate(self):
        if super().activate() == input("Enter a activate or not??"):
            return 'yes activated'
        else:
            return 'Not activated'



obj = Customer(101,'rahim','qatar','yes created','No not updated')
print(obj.__dict__)
print(obj.is_activate())'''


'''
Bank
    name,account,current
    
microfinace name,id,---(bank)
    method, current ammount money deduct.



'''

'''class SBI:
    def __init__(self,name,account,current_balance=1000):
        self.name = name
        self.account=account
        self.current_balance = current_balance


class AnapuranaMF(SBI):
    def __init__(self,mf_name,name,account,current_balance):
        self.mf_name = mf_name
        super().__init__(name,account,current_balance)

    def debit_amount(self,debit_amount):
        if self.current_balance>=debit_amount:
            self.current_balance = self.current_balance-debit_amount
            return self.current_balance,debit_amount


obj = AnapuranaMF('Anapurna','SBI',1234,2000)
print(obj.debit_amount(1500))'''

#Multiple :- inherite from more than one parent class
# A child class inherit many class, and use all class attributes and variables and methods
#MRO :- method resolution order
'''
MRO used in Multiple inheritnace only, when both the class. method name is same .
in that multple inheritnace use MRO order, where which class inherite first
the class order level is first.

'''

'''class A:
    def f1(self):
        return 'Class A f1 function'

    def f4(self):
        return 'Class A f4 function'

class B:
    def f2(self):
        return 'Class B f2 function'

class C:
    def f3(self):
        return 'Class C f3 function'

    def f4(self):
        return 'Class C f4 function'

class D(C,A,B):
    def f3(self):
        return 'Class D f3 function'


obj = D
print(obj.f1(''))
print(obj.f2(''))
print(obj.f3(''))
print(obj.f4(''))
'''

#Multi-Level Inheritance :- a chaining inheritance

#familary st :-
'''
class A :- grand parent

Class B :- Parent, Grand parent inherites from parent class, so now parent is use
all methods and attributes.

class C :- son , parent class inherites from son class, so now son can use parent and gp all methods


class D :- grand son, gs inherites from son, so now gs can use son,parent and gp all the methods. 
'''

'''class A: # gp
    a = 10
        
    
class B(A):#parent--- a-10,b=20
    b = 20
    
class C(B):#son, c-30,b-20,a-10
    c = 30
    
    
    
class D(C):#grand son, d-40,c-30,b-20,A-10
    d = 40'''


#herarchical inheritance :- One parent inherties from multiple child class,

'''class school:
    playground = ['cricket','football']


class Nineth(school):
    bench = 83
    

class tenth(school):
    chairs = 56'''


#Multiple inheritnance
#Base account

'''class Account:

    def __init__(self,onwer:str,opening_balanace:float=0.0):
        self.owner = onwer
        self.balance = opening_balanace

    def deposite(self,amount:float,**kwargs):
        if amount<=0:
            return 'Deposite amount is not valid, please enter more than 0'
        self.balance +=amount
        return self.balance

    def withdraw(self,amount:float):
        if amount<=0:
            return 'not possiable below 0 amount'

        if amount>self.balance:
            return ('not possiable ,'
                    'that much amount is not avl in ur account,'
                    f' account balance is {self.balance}')

        self.balance-=amount
        return self.balance


class MutualFund:

    def total_investment(self,investment):
        self.investment = investment
        return self.investment


class SIP(Account,MutualFund):
    def __init__(self,onwer,opening_balanace,sip_account_balance):
        super().__init__(onwer, opening_balanace)
        self.sip_account_balance=sip_account_balance


    def withdraw(self,amount:float):
        if amount<0:
            return 'not possiable'
        self.sip_account_balance-=amount
        return self.sip_account_balance

    def deposite(self):
        self.sip_account_balance +=int(super().total_investment(1400))
        return f'total amount {self.sip_account_balance} and add amount is {super().total_investment(1400)}'


obj = SIP('SBI',11000.00,10000)
print(obj.deposite())'''

#polymerprisim
'''
#poly :- many
prisim :- differnt forms

method overlloading:- (Compile time execution)
A class have two differenet method but same both the method 
name and parameter acount is same , its called method overloading.but python doesnot
support method overloading due to garbage collection,  java8, java17 , java21 are supported..

class A:
    
    def f1(self,a,b):
        pass
    
    def f1(self,c,d):
        pass

method overrding (Run time execeution):-
 Parent class and Child class have same method name and parameter count'
is same, known as method overriding , its support python.

class A:
    
    def f1(self,a,b):
        pass
    
    
class B(A):
    
    def f1(self,c,d:
        pass
'''

#Encapsulation:-
'''
it means wrapping variables(data) and methods(functions) into a single unit (class).
while restrcting direct access to some variable for better security . maintainability
and data hiding

1.public memebers accesbile everyhere (only name)
2.protected memebers :- Indicated by single underscore(_name). meant for internal use 
(but still accesbile)
3.private memebers:- Indiicate by double underscore (__). not direct;y accessible outside the class. 
'''

'''class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder =account_holder # public member
        self._balance = balance
        self.__pin = "1234"


    def deposite(self,amount):
        if amount>0:
            self._balance += amount
            print(f"Deposite {amount}, new balance {self._balance}")
        else:
            print("Enter a valid deposite amount")

    def withdraw(self,amount,pin):
        if pin == self.__pin:
            if amount <= self._balance:
                self._balance -=amount
                print(f"withdraw {amount}, new balance is {self._balance}")
            else:
                print("Insifficent fund")
        else:
            print("Invalid pin")


    def get_balance(self):
        return self._balance

    def set_pin(self,old_pin,new_pin):
        if old_pin == self.__pin:
            self.__pin =new_pin
            print("Pin updated")
        else:
            print("Incorrect pin")


account = BankAccount("Chandra",50000)

#public var
print(account.account_holder)
#protected var
print(account._balance)
#private
# print(account.__pin)'''

# account.deposite(2000)
# account.withdraw(34000,'1234')
# account.get_balance()
# account.set_pin("1234","0987")
# account.withdraw(10000,"1234")

#Abstraction

'''
Abstraction is the process of hidning the implimentattion details and showing only
essential features of an object.

Adv 

Provides a blueprint for the other classes.
Ensure the consistency across different implementations
Helps in reducing complexity by focusing only on required behvaiour

How to achive abstraction in python:-
---------------------------------

python provides abstraction mainly using the abc mdoule.

'''

'''from abc import ABC,abstractmethod

#ABC :- class
#abstracmetod :- method

class Payment(ABC):

    @abstractmethod
    def pay(self,amount):
        pass

    @abstractmethod
    def refund(self,amount):
        pass

class CrediCardPayment(Payment):
    def pay(self,amount):
        print(f"Paid {amount} using credit card")

    def refund(self,amount):
        print(f"Refund {amount} to credit card")



class UPIpayment(Payment):
    def pay(self,amount):
        print(f"Paid {amount} using UPI Se")

    def refund(self, amount):
        print(f"Refund {amount} to UPI")


payment1 = CrediCardPayment()
payment1.pay(500)
payment1.refund(200)

payment2 = UPIpayment()
payment2.pay(1000)
payment2.refund(300)
'''

#what is  multithreading
'''
Run multiple threads inside one process.
It is good for I/O bound task(waiting for API calls,File read and write
Limited by python's GIL(Global interpeter lock)- Cpu -heavy task don't speed up much.

'''
'''what is I/O bound :-

def f1(parameter):
    logic (api, file read, write , db query)
    return data

f1(argument)

core -- A| B |  C | D  |'''

'''import threading
import time


def task(name,dealy):
    print(f"thread {name} starting")
    time.sleep(dealy)
    print(f"thread {name} finished after {dealy} seconds")



threads = []

for i in range(3):
    t = threading.Thread(target=task,args=(i,i+1))
    threads.append((t))
    t.start()

for t in threads:
    t.join()

print('All the threads completed')'''

# what is multiprocessing in python
'''
Ruth multiple process(Separate memory and interpeter)
Here is no GIL restriction
Best of cpu-bound task(calculation,data crunching)
'''

import multiprocessing
import time

def compute(number):
    print(f"Process {number} starting")
    res = sum(i*i for i in range(10_000_00))
    print(f"process {number} finished with result {res}")


if __name__ == '__main__':
    process= []
    for i in range(4):
        p = multiprocessing.Process(target=compute,args=(i,))
        process.append(p)
        p.start()

    for p in process:
        p.join()

    print("All process completed")





#Exception handeling
#6pm :- AWS





















