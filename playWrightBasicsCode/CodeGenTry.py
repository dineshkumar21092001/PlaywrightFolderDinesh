import pytest
import json
import time
from playwright.sync_api import Playwright

from API.apiBase import APiUtils

def user_credentials_list():
    with open('data\credentials.json') as f:
        test_data = json.load(f)
        user_credentials_list = test_data["userCredentials"]
        return user_credentials_list


@pytest.mark.parametrize('user_credentials', user_credentials_list())
def test_loginPage(playwright: Playwright,user_credentials):
    browser = playwright.chromium.launch(headless=False , channel="msedge")
    page=browser.new_context().new_page()

    class_ApiUtils=APiUtils()
    creteOrder=class_ApiUtils.createOrder(playwright,user_credentials)

    #Login Page
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill(user_credentials["email"])
    page.get_by_placeholder("enter your passsword").fill(user_credentials["password"])
    page.get_by_role("button",name="login").click()
    time.sleep(3)
