#get,post,put,patch,delete
import requests

from TREENETRACLASSNOTES.TREENETRA_AT_20.API.rest_api_reqres import payload

#data fetch----------------get-------------------------------------------
'''url = 'http://127.0.0.1:5000/api/users'
response = requests.get(url)
data = response.json()

for i in data:
    print(i)'''

#create data :- post-------------------------------------------------------
'''url = 'http://127.0.0.1:5000/api/users'
# {'address': 'cuttack', 'batch': '19', 'email': 'vivek@gmail.com', 'emp_id': '1', 'name': 'Vivek das', 'password': 'Password@123', 'phone': '1234567890'}

payload = {
    "address":"Bhubaneswar",
    "batch": "21",
    "email":"anil@gmail.com",
    "name":"Anil Dominar",
    "password":"Password@123",
    "phone":"123456789"
}


response = requests.post(url,json=payload)

if response.status_code == 201:
    print(response.json())
else:
    print(response.status_code)'''


#----------------------------update the resource:- put ----------------------------

'''url = 'http://127.0.0.1:5000/api/users'
emp_id = 2
updated_data = {
    "name":"Chandan Kumar",
    "email":"chandan@gmail.com",
    "phone":"0987654321",
    "address":"Kendrapada",
    "batch":"001",
    "password":"Password@123"
}

response = requests.put(f"{url}/{emp_id}",json=updated_data)
print(response.status_code)
print(response.json())'''

#----------------------------------------patch:- partially updated--------------------

'''url = 'http://127.0.0.1:5000/api/users'
emp_id = 1
patch_data = {"address":"jagatpur"}

response = requests.patch(f"{url}/{emp_id}",json=patch_data)

print(response.status_code)'''


#-------------------------------delete a data :- delete


url = 'http://127.0.0.1:5000/api/users'
emp_id = 2

response = requests.delete(f"{url}/{emp_id}")

print(response.json())


#