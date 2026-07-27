import time

import pytest
from playwright.sync_api import Page, expect

'''def test_playwrightbasic(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/")'''

def test_coreLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("SivaMeemachi")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    expect(page).to_have_screenshot("loginpage.png")
    #page.get_by_role("")
    sumOfNumbers("5123")
    print(sumOfNumbers("5123"))
    print("Output is Above")
    time.sleep(5)

def sumOfNumbers(num):
    sum=0
    for ch in str(num):
       sum+=int(ch)
    return(sum)

@pytest.mark.smoke
def test_sumOfNumbers1():
    sum=0
    for ch in str("5555"):
       sum+=int(ch)
    print("Inside SumOfNumbersTest")
    return(sum)