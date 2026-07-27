import time
from playwright.sync_api import Page
def test_OperationsInGreenkart(page: Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    columnHeadingLists=page.locator("//th")
    rowHeadingLists=page.locator("//tr/td[1]")
    priceColumnIndex=0
    bananaRowIndex=0
    for i in range(columnHeadingLists.count()):
        if(columnHeadingLists.nth(i).text_content()=="Price"):
            priceColumnIndex=i+1
            break


    print("Index of price = ",priceColumnIndex)
    for i in range(rowHeadingLists.count()):
        #print("1234567890")
        print(rowHeadingLists.nth(i).text_content())
        if(rowHeadingLists.nth(i).text_content()=="Wheat"):
            bananaRowIndex=i+1
            break
    print("Index of banana = ",bananaRowIndex)
    priceOfBanana=page.locator(f"(//tr/td[{priceColumnIndex}])[{bananaRowIndex}]").text_content()
    print("Price of banana is",priceOfBanana)
    #time.sleep(3)
