

class AgelimitException(Exception):
    def __init__(self,age,message="Age must be 18 or above."):
        self.age = age
        self.message = message
        super().__init__(f"{self.message} Provide age: {self.age}")


def register_age(age):
    if age<18:
        raise AgelimitException(age)
    else:
        print('registation done')


#custom exception 2

class InvlaidAmountException(Exception):
    def __init__(self,amount,message= "Invalid transation amount"):
        self.amount = amount
        self.message = message
        super().__init__(f"{self.message} Amount :- {self.amount}")

#custome exception 3

class BlacklistedAccountException(Exception):
    def __init__(self,account_id,message = "Account is blacklisted"):
        self.account_id = account_id
        self.message = message
        super().__init__(f"{self.message} Account id is :- {self.account_id}")


register_account = ['ACC100','ACC101','ACC102','ACC103']

amount_list = [100,200,500,2000]
def create_payment_link(account_id,amount):
    if account_id not in register_account:
        raise BlacklistedAccountException(account_id)
    if amount not in amount_list:
        raise InvlaidAmountException(amount)


