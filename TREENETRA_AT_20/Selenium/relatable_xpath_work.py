from selenium import  webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

from selenium.webdriver.common.devtools.v135.dom import discard_search_results

driver = webdriver.Chrome()

#facebook
'''url = 'https://www.facebook.com/r.php?entry_point=login'
#navigate the url
driver.get(url)
username = driver.find_element(By.XPATH,"//input[@name='firstname']").send_keys("chandra")'''


#flipkart
#
#indexing path

'''url = 'https://www.flipkart.com/'
driver.get(url)
time.sleep(2)
text = driver.find_element(By.NAME,'q').send_keys('mobile')
time.sleep(3)

checbox_3rd = driver.find_element(By.XPATH,"(//div[@class='XqNaEv'])[3]").click()
time.sleep(2)'''


#text- string path :- text()
'''url = 'https://www.flipkart.com/'
driver.get(url)
time.sleep(2)
text = driver.find_element(By.NAME,'q').send_keys('mobile')
time.sleep(3)

vivo_checkbox = driver.find_element(By.XPATH,"//div[text()='vivo']").click()
time.sleep(3)'''


#contains() in xpath, its match the partial text as well
# //tagnem[conatins(function/@attribute,'value')]


'''url = 'https://www.flipkart.com/'
driver.get(url)
time.sleep(2)
text = driver.find_element(By.NAME,'q').send_keys('mobile')
time.sleep(3)

motorola_checkbox = driver.find_element(By.XPATH,"(//div[contains(text(),'MOTOR')])[1]").click()
time.sleep(3)'''

#normalize-space :- reamoves leading and tralling spacs from text

'''url = 'https://www.flipkart.com/'
driver.get(url)
time.sleep(2)

get_data = driver.find_element(By.XPATH,"(//a[normalize-space(text())='Cancellation & Returns'])[2]")
print(get_data.text)'''


#parent  :- //tagname[@attribute='value]/parent::tagname
#praent/child
#sibling :-
# follwing sibbling, :- //tagname[@attribute = 'value']/follwoing-sibling::tagname -forwrad
# precedding sibling:-  //tagname[@attribute = 'value']/preceding-sibling::tagname -backward
#startswith , endswith


#siblings
'''url = 'https://www.flipkart.com/'
driver.get(url)
time.sleep(2)
text = driver.find_element(By.NAME,'q')
text.send_keys('mobile')
text.send_keys(Keys.ENTER)
time.sleep(3)

#click check box help of using siblings
check_box = driver.find_element(By.XPATH,"//div[text()='MOTOROLA']/preceding-sibling::div").click()'''

#use

# url = 'https://www.flipkart.com/'
# driver.get(url)
# time.sleep(2)
# text = driver.find_element(By.NAME,'q')
# text.send_keys('samsung and apple')
# text.send_keys(Keys.ENTER)
# time.sleep(3)
#
# samsung_first_element = driver.find_element(By.XPATH,"//div[text()='Samsung Galaxy S24 5G (Cobalt Violet, 256 GB)']/following-sibling::div/span[@class='Wphh3N']/span/span[1]")
# print(samsung_first_element.text)

#all fetch
url = 'https://www.flipkart.com/'
driver.get(url)
time.sleep(2)
text = driver.find_element(By.NAME,'q')
text.send_keys('samsung and apple')
text.send_keys(Keys.ENTER)
time.sleep(3)

all_samsung_mobile_names = driver.find_elements(By.XPATH,"//div[contains(text(),'Samsung Galaxy')]")

ratings = driver.find_elements(By.XPATH,"//div[contains(text(),'Samsung Galaxy')]/following-sibling::div/span[2]/span/span[1]")

for key,value in zip(all_samsung_mobile_names,ratings):
    print(key.text,value.text)

time.sleep(2)
driver.quit()

