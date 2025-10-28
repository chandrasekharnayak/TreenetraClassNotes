import requests

BASE_URL = "https://reqres.in/api"


#---------------------GET------------------------

def list_user():
    response = requests.get(f"{BASE_URL}/users?page=2")
    #verification(if condition) and validation(assert)
    '''if response.status_code == 400:
        data = response.json()
        return data'''

    assert response.status_code == 201
    data = response.json()
    return data

def single_user():
    response = requests.get(f"{BASE_URL}/users/2")
    if response.status_code==200:
        data = response.json()
        return data


def single_user_not_found():
    response = requests.get(f"{BASE_URL}/users/23")
    assert response.status_code == 404
    return response.text


def list_resource():
    response = requests.get(f"{BASE_URL}/unknown")
    response.status_code == 200
    return response.json()


# print(list_user())
# print(sigle_user())
# print(single_user_not_found())

print(list_resouce())

# parameter:-
'''path parameter:- after domain name, which one provide the next page, known as path parameter

https://www.domain.ext/path/path/path

query parameter:- too many data

https://www.domain.ext/
https://reqres.in/api/users?page=2

100 -- can

www.domain.ext?can=4'''

