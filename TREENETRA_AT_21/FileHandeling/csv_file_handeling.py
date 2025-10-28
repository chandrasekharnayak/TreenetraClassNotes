#how write the data on csv file. using list

# csv.writer()
# csv.DictWriter

import csv

#create a csv file help of python
'''columns = ["id","name","salary","address"]

rows = [
    [101,"Abhishek",80000,"Maharastra"],
    [102,"Sahil",90000,"Gujrat"],
    [103,"Rustam",85000,"Odisha"]
]

with open("data.csv","w",newline="") as csv_file:
    write_columns = csv.writer(csv_file)
    #write_columns.writerow()-- single row
    write_columns.writerow(columns)
    write_columns.writerows(rows)'''

# read csv, return a list
'''with open("data.csv",mode="r") as csv_file:
    reader = csv.reader(csv_file)
    for index,row in enumerate(reader):
        if index==1:
            print(row)
            break'''


#read and write the data help of dict

'''data = [
    {"id":101,"name":"sahil","salary":80000,"address":"pune"},
    {"id":102,"name":"ragav","salary":90000,"address":"mumbai"},
    {"id":103,"name":"santu","salary":85000,"address":"nagpur"},
]

with open("data_dict.csv",mode="w",newline="") as file:
    fieldnames = ["id","name","salary","address"]
    writer = csv.DictWriter(file,fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)'''


#read in dict

'''with open("data_dict.csv",mode="r") as csv_file:
    reader = csv.DictReader(csv_file)
    for row in reader:
        if row['id']=='102':
            print(row)'''


