'''from playwright.sync_api import sync_playwright
# from playwright.async_api import async_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.flipkart.com/")
    print(page.title())
    browser.close()'''



# api :- communucation channel :- app to app, server to server --- url/uri

#locaters in playwright

# 1.By Role

'''page.get_by_role("tagname",name= '')
page.get_by_role("button",name="login")'''


# 2.By Text
'''page.get_by_text("Log in")'''

#3.By Label
'''page.get_by_label()'''

#4. By Placeholder
'''page.get_by_placeholder('First name')
'''
#5. By Title
'''page.get_by_title()
'''
# 6. By Test Is

'''page.get_by_test_id('u_0_8_oR')'''


# 7.By Locaer
'''
page.locater(css='')
page.locator(xpath = '')'''


#Basic actions in playwright

'''from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto('https://www.facebook.com/')

    #fill
    username = page.locator("//input[@name='email']")
    username.fill("7008379108")

    #fill
    password = page.locator("input[name='pass']")
    password.fill("abcd")

    #click
    submit = page.locator("//button[@type='submit']")
    submit.click(delay=100)

    time.sleep(5)
    #keyowrd
    # page.keyboard.press("Enter")

    browser.close()'''




#Handeling iframe

'''frame = page.frame(name = "frame-name")
frame.locator("").click()'''

#Handel new window or tabs

'''with page.context.expect_page() as new_page_info:
    page.locator("text = Open new windows").click()
    
new_page = new_page_info.value
'''

#Handeling popups and alerts in playwright.


#accept alert
'''page.once("dialog",lambda dialog: dialog.accpet())

#dismiss alert
page.once("dialog",lambda dialog:dialog.dismiss())

#prompt
page.once("dialog",lambda dialog:dialog.accpet("Mu text or input"))'''


#how handel the dropdowns in playwright
#selective dropdown

'''page.locater("select_tagname#id").select_option("IN") #by value

page.locater("select_tagname#id").select_option(label = "India") #by label'''


#auto selective :- fetch multiple elements

'''items = page.locater("").all_text_contenets()
print(items) # list of items

for i in items:
    if i.text == 'value':
        i.click()'''


#excute js in playwright
'''res = page.evalute("js scripts")
'''

#playwright took the screenshot
'''page.screenshot("file_name")
'''

#playwright adv mechnisim.
# 1.cross browser testing(chorimium, firefox, webkit)

'''from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    for browser_type in [p.chromium,p.firefox,p.webkit]:
        browser = browser_type.launch(headless =False)
        page = browser.new_page()
        page.goto("https://www.facebook.com/")
        print(f"{browser_type.name}")
        browser.close()'''


# 2.Parallel testing in playwright(without using any framework)
'''
I/O bound- input and output :- db connection, file handeling, could connection(mulltiprocessing)
CPU bound :- normal programs, ds, dt, class, function(multi threding)

'''
#
# function :- login
# function :- dashboard- 3
# function:- settingf- 3
# function :- plans- 3
#
# 3


# from playwright.sync_api import sync_playwright
i'''mport concurrent.futures


def run_test(browser_name):
    with sync_playwright() as p:
        browser = p.browser_name.launch(headless=True)
        page = browser.new_page()
        page.goto("url")
        page.screenshot("exm.png")
        browser.close()


if __name__ == '__main__':
    browser = ['chromium','firefox','webkit']
    with concurrent.futures.ThreadPoolExecutor() as excutor:
        excutor.map(run_test,browser)
'''

#some important method in playwright

#1. page navigation

page.goto()
print(page.url)
print(page.title)

#2. Element intraction
page.click()
page.fill()
page.press()

# 3. locaters
locater = page.locater()
locater.count()

#4. waits
page.wait_for_selector("path",delays=3000)

#frame and window

frame = page.frame(name='frame_namne')
print(frame.url)

new_page = page.context.new_page()
new_page.goto(url)

#alert and pop :- dialog

page.on("dialog",lambda dialog:dialog.accept)

#mouse and keyborad intraction

page.mouse.click(x,y)
page.mouse.click(100,200)

page.keyboard.type("hello palywright")
page.keyboard.press('Enter')






