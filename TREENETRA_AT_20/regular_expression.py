#Regular expression(regex) allow  us to serach, match, and manuipulate strings using patterns
#Python regex used in re module

import re
# print(dir(re))

'''
re.match()
re.search()
re.findall()
re.sub()
re.split()'''

#example 1

# text = "The rain % in spain &"

#search

# match = re.search(r"rain",text)
# print(match)
#
# match = re.search(r"%",text)
# print(match)

#find all
# li = re.findall(r'\b\W\b',text)
# print(li)

# for i in li:
#     if i == 'rain':
#         print(i)

#example 2

'''Email id is valid or not'''
'''
a@d.i

name :- upper case, lower case, digit,_,.
k_csnayak108
k.csnayak108

@

domain - upper and lower and digit

.

extension :- upper, lower ,didgit
'''

# check the email id valid or not
import re

'''pattern =r'[a-zA-Z0-9_.]+@[a-zA-Z0-9]+\.[a-zA-Z0-9]+$' # matchh

user_input = input('Enter your email id :-')

if re.match(pattern,user_input):
    print('Valid email')
else:
    print('Invalid email')
'''


# they are provide the text of many emails, wants find which are valid email , in a list, findall

pattern = r'[a-zA-Z0-9_.]+@[a-zA-Z0-9]+\.[a-zA-Z0-9]{1,}'

text = '''abc123@gmail.com, yu@yahoo.in, 45+@gmai.com, suno_sunao_life_banao123@hotmail.com, yes%gmail_com
        '''

list_of_mail = re.findall(pattern,text)
print(list_of_mail)


# name = [a-zA-Z0-9_.]
# +@
# domain = [a-zA-Z0-9]
# +\.
# [a-zA-Z0-9]+$

ipv4 192.168.0.1
ipv6 : 255.255.255.255

























