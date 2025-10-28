# Syntax

# var = open(file_location,mode)


#Escap Char:- used in string

# print("Hello\vworld")
# \n
# \v
# \t
# \b

# path = r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_21\FileHandeling\file_handeling.txt"
# var = open(path,"r")
# data = var.read()
# print(data)

# data = var.readline()
# print(data)
#
# data2 = var.readline()
# print(data2)
#
# data3 = var.readline()
#
# print(data3)

#readlines

# line = int(input("Enter a line number:-"))
# data = var.readlines()
# print(data[line-1])
#
# for i in data:
#     print(i)
# var.close()
# print(var.closed)

#read():- read the completed of a file.
# , readline():- each line read
# , readlines():- each all lines and store in a list

# path1 = r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_21\FileHandeling\file_handeling.txt"
# path2  =  r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_21\FileHandeling\f1.txt"
# path3 =    r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_21\FileHandeling\f3.txt"
#
#
# with open(path1,"r") as var ,open(path2,"r") as var2 , open(path3,"r") as var3  :
#
#     data = var.readlines()
#     data2 = var2.read()
#     data3 = var3.read()
#
#     print(data,)
#     print(data2,data3)
# print(var.closed)

#write and append :- write , writelines

# path =  r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_21\FileHandeling\f1.txt"
# path2 =    r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_21\FileHandeling\f2.txt"
#
# lines = ["Rakesh\n","Suresh is good boy\n","Undertaker is a good figher"]
# with open(path,"w") as file, open(path2,"a") as file2,open("f3","w") as file3:
#     file.write("Hello TREENETRA")
#     file2.write("\nHello TREENETRA")
#     file3.write("Hi")
#     file3.writelines(lines)


import csv
import pandas
import json
