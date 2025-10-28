from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

driver = webdriver.Chrome()

file_path = os.path.abspath('ecom.html')

driver.get(file_path)

#how many products are buy in the month of feb?
'''feb_month = driver.find_elements(By.XPATH,"//th[text()='Month']/ancestor::thead/following-sibling::tbody//td[text()='Feb']")
print('feb month total products:-',len(feb_month))'''

#in a first quter
'''buy_first_quter = driver.find_elements(By.XPATH,"//th[text()='Month']/ancestor::thead/following-sibling::tbody//td[text()='Feb' or text()='Mar' or text()='Jan']")
print('first quter data:-',len(buy_first_quter))'''

#each quter total product print quter wise

# li = [("Jan", "Feb", "Mar"), ("Apr", "May", "Jun"),("July","Aug","Sept"),("Oct","Nov","Dec")]
#
# for i in range(len(li)):
#     each_quter = driver.find_elements(By.XPATH,f"//th[text()='Month']/ancestor::thead/following-sibling::tbody//td[text()='{li[i][0]}' or text()='{li[i][1]}' or text()='{li[i][2]}']")
#     print(li[i][0],li[i][1],li[i][2])
#     print(len(each_quter))


#what are the product by in jan, print those name in a list.

'''product_by_in_jan = driver.find_elements(By.XPATH,"//td[text()='Jan']/preceding-sibling::td[3]")
print('number of product in jan:-',len(product_by_in_jan))

list = []
for i in product_by_in_jan:
    list.append(i.text)

print(list)'''

#first quter buy each product name , with month. {jan:[],'feb':[],'march':[]}
# first_quater = ['Jan','Feb','Mar']
#
# di = {}
# for i in first_quater:
#     each_month = driver.find_elements(By.XPATH,f"//td[text()='{i}']/preceding-sibling::td[3]")
#     li = []
#     for j in each_month:
#         li.append(j.text)
#     di[i]=li
#
# for k,v in di.items():
#     print(k,v)

#each quter-- dict or list of dict




#januray month total product price.

'''jan_sum = 0
jan_price = driver.find_elements(By.XPATH,"//td[text()='Jan']/preceding-sibling::td[1]")
len_of_jan = len(jan_price)

for i in jan_price:
    jan_sum = jan_sum +eval(i.text)

avg = jan_sum/len_of_jan
print(avg)'''

#januray month prouduct price avg.
#1st quter
#each quter
#fy year

#in which month, highest product by

year = ["Jan", "Feb", "Mar", "Apr", "May", "Jun","July","Aug","Sept","Oct","Nov","Dec"]

di = {}
for i in year:
    each_year = driver.find_elements(By.XPATH,f"//td[text()='{i}']/preceding-sibling::td[1]")
    total_product_of_each_month = len(each_year)

    each_year_sum = 0
    for j in each_year:
        each_year_sum = each_year_sum+eval(j.text)

    di[i]=[each_year_sum,total_product_of_each_month]

max_purchase_month = 0
max_month = None

for month,value in di.items():
    if value[0]>max_purchase_month:
        max_purchase_month = value[0]
        max_month = month

print(max_month,max_purchase_month)
print(di)




time.sleep(2)
driver.quit()
