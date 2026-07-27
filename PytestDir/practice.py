import time
from time import thread_time, sleep

from playwright.async_api import Playwright
from playwright.sync_api import Page, expect


def test_launchBrowser(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com")
    page.get_by_role("button", name="filed1").fill("")
    page.get_by_lable()
    page.get_by_id()
    page.locator('//a[@text="dinesh"]').filter(name="dinesh").fill("")
    expect(page.get_by_role("button")).to_have_count()
    expect(page.get_by_role("button")).to_be_visible()

def test_launchBrowser2(playwright:Playwright):
    b = playwright.chromium.launch(headless=False)
    p=b.new_page()
    p.goto("https://rahulshettyacademy.com/loginpagePractise/")
    p.get_by_label("Username").fill("rahulshettyacademy")
    p.get_by_role("textbox", name="password").fill("Learning@830$3mK2")
    p.get_by_role("textbox", name="password").fill("Learning@830$3mK")
    p.get_by_role("checkbox",name="TERMS").click()
    p.get_by_role("button",name="sign in").click()
    expect(p.get_by_text("Incorrect username/password")).to_be_visible()
    time.sleep(2)

def test_AddToCart(playwright:Playwright):
    b = playwright.chromium.launch(headless=False)
    p = b.new_page()
    p.goto("https://rahulshettyacademy.com/client/#/dashboard/dash")
    p.get_by_role("textbox", name="email").fill("dinesh200109@gmail.com")
    p.get_by_placeholder("enter your passsword").fill("1234567890")
    p.get_by_role("button",name="login").click()
    expect(p.get_by_text("ADIDAS ORIGINAL")).to_be_visible()
    '''
    ADIDAS_ORIGINAL = p.get_by_text("ADIDAS ORIGINAL")
    ADIDAS_ORIGINAL.locator("button", has_text="Add To Cart").click()
    ADIDAS_ORIGINAL = p.locator("//div[@]")
    '''
    #p.locator("div", has_text="ADIDAS ORIGINAL").get_by_role("button", name="Add To Cart").click()
    expect(p.locator("//div[@class='card-body']").filter(has_text="ADIDAS ORIGINAL"))
    ADIDAS_ORIGINAL = p.locator("//div[@class='card-body']").filter(has_text="ADIDAS ORIGINAL")
    #ADIDAS_ORIGINAL.locator("//button[contains(text()='Add To Cart')]").click()
    expect(ADIDAS_ORIGINAL.get_by_role("button",name='Add To Cart'))
    ADIDAS_ORIGINAL.get_by_role("button", name='Add To Cart').click()
    ZARA_COAT=p.locator("//div[@class='card-body']").filter(has_text="ZARA COAT")
    ZARA_COAT.get_by_role("button",name='Add To Cart').click()
    expect(p.get_by_text("Product Added To Cart")).to_be_visible()
    # p.get_by_role("button",name='Cart').click() Not working
    p.locator("//li/button").filter(has_text="Cart").click()
    #p.get_by_role("button",name='Cart').click() Not working
    expect(p.get_by_role("button",name='Buy Now'))
    numOfItems1=p.get_by_role("button",name='Buy Now').count()

    numOfItems2=p.locator("//button[contains(text(),'Buy Now')]").count()
    time.sleep(2)
    print("numOfItems1:",numOfItems1)
    print("numOfItems2:",numOfItems2)
    countOfItems=p.get_by_text('MRP').count()
    print("countOfItems is",countOfItems)
    #assert numOfItems==2
    products=p.locator("//*[@class='itemNumber']/following-sibling::h3")
    for i in range(countOfItems):
        product =products.nth(i)
        title=product.text_content()
        print("title:",title)
        #product.get_by_text("Buy Now").click()
    print("1111111111111111111111111111111111111111")
    products2=p.locator('.infoWrap')
    for i in range(countOfItems):
        product=products2.nth(i)
        product.get_by_text("Buy Now").click()
        break
    time.sleep(3)