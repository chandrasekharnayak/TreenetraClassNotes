import time
import os
from playwright.sync_api import sync_playwright

def automate_test_site():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        #Navigate the url
        page.goto("https://testautomationpractice.blogspot.com/")
        print(f"title :- {page.title()}")

        #==================================Fill basic form filed==================================
        page.fill("#name","TREENETEA")
        page.fill("#email","treenetra@test.com")
        page.fill("#phone","0987654321")
        page.fill("#textarea","Bhubaneswar")
        print("Filled from fields")


        #==========================================Select Gender==========================
        page.check("#male")
        print("Selected Male Gender")

        #============================================Select Days=======================
        page.check("#sunday")
        page.check("#saturday")
        print("Select saturday and sunday")

        #==========================================DropDown===================================
        page.select_option("#country",value="india")
        print("Selected Country  is india")

        #========================================Scroll and Select the colour===================
        page.evaluate("window.scrollBy(0,150)")
        page.select_option("#colors",value="green")
        print("Selected Colour is Green")

        #=======================================Upload single File===============================


        single_file_path ="async_api_playwright.py"
        page.set_input_files("#singleFileInput",single_file_path)
        page.click("(//button[@type='submit'])[1]")
        print(page.locator("#singleFileStatus").text_content())


        #====================================Upload multiple file===========================
        file1 = 'async_api_playwright.py'
        file2 = 'sync_api_playwright.py'

        page.set_input_files("#multipleFilesInput",[file1,file2])
        page.click("(//button[@type='submit'])[2]")
        print(page.locator("#multipleFilesStatus").text_content())


        time.sleep(3)
        browser.close()



if __name__ == '__main__':
    automate_test_site()

