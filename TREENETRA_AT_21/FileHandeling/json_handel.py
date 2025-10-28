import json

#loads:- python obj to json obj-- serilization
#dumps :- json obj to python obj -- de-serilization

'''with open("json_data.json","r") as json_file:
    data = json_file.read()
    new_data = json.loads(data)
    print(type(new_data))'''


di = {
    "page": 2,
    "per_page": 6,
    "total": 12,
    "total_pages": 2
}

json_data = json.dumps(di)
print(type(json_data))