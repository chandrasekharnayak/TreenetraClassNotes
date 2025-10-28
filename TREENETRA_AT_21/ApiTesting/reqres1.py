#!/usr/bin/env python3
# pip install requests

import os
import requests


BASE_URL = "https://reqres.in/api"


#get
'''def get_list_users() -> Tuple[bool, int]:
    # name = "GET list users"
    url = f"{BASE_URL}/users"

    response = SESSION.get(url,params={"page":2},timeout=TIMEOUT)
    assert response.status_code == 200
    data = response.json()
    return data'''

#post
'''def post_create_user():
    name = "POST create user"
    url = f"{BASE_URL}/users"
    headers = {"x-api-key": "reqres-free-v1"}
    params = {
    "name": "morpheus",
    "job": "leader"
}
    response = requests.post(url,headers=headers,json=params)
    return response.status_code,response.json()

print(post_create_user())'''

#put
'''def put_update_user(user_id: str = "2") -> Tuple[bool, int]:
    name = "PUT update user"
    url = f"{BASE_URL}/users/{user_id}"
    headers = {"x-api-key": "reqres-free-v1"}
    params = {
    "name": "morpheus",
    "job": "zion resident"
}
    response = requests.put(url,headers=headers,json=params)
    return response.status_code,response.json()

print(put_update_user())'''


#delete
'''def delete_user(user_id: str = "2"):
    name = "DELETE user"
    url = f"{BASE_URL}/users/{user_id}"
    headers = {"x-api-key": "reqres-free-v1"}
    response = requests.delete(url,headers=headers)
    assert response.status_code == 204
    return response.status_code

print(delete_user())'''

#post, token generation

def post_registration_succesfull():
    url = f"{BASE_URL}/register"
    headers = {"x-api-key": "reqres-free-v1"}
    params = {
    "email": "eve.holt@reqres.in",
    "password": "pistol"
}
    response = requests.post(url,headers=headers,json=params)
    if response.status_code == 200:
        data = response.json()
        return data['token']




valide_token = {'jwt_token':post_registration_succesfull()}
print(valide_token)
