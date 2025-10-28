from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser =p.chromium.launch(headless=False)
        page = browser.new_page()


        #go to url
        page.goto("https://www.wikipedia.org/")
        print("title:-",page.title())
        time.sleep(3)

        page.locator("//input[@name='search']").fill("Playwright (software)")
        page.keyboard.press("Enter")

        time.sleep(5)



        browser.close()

if __name__ == '__main__':
    run()

'''#Locaters in Playwright

page.locator("css selector")
page.locator("text selector")

#Role Selector
page.get_by_role("button",name="submit")
page.get_by_role("dropdown",name="dp_element")


#Placeholder
page.get_by_placeholder("placeholder").fill("text")


#Label Loactor
page.get_by_label("Tagname").fill("text")

#Test id
#data-testid, data-test

page.get_by_test_id("id_name").click()


# Xpath

page.locater("xpath")

#Imndex base loactor
page.loactor("tagname").nth(2).click()













'''