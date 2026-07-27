
import pytest
from playwright.sync_api import Playwright
from pageObjects.loginPage import LoginPage
from create_order_by_CucumberCredentials import orderItem

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )
    parser.addoption(
        "--url_name", action="store", default="https://rahulshettyacademy.com/client", help="server selection"
    )

@pytest.fixture(scope="session")
def browserInstance(playwright: Playwright,request):
    browser_name=request.config.getoption("--browser_name")
    url_name=request.config.getoption("--url_name")
    browser=playwright.chromium.launch(headless=False , channel=browser_name)
    page=browser.new_context().new_page()
    return page


def test_TrialEndToEnd(playwright: Playwright,browserInstance):
    emailId = 'dinesh200109@gmail.com'
    password = '1234567890'
    orderItm= orderItem()
    OrderId=orderItm.createOrder(playwright,emailId,password)
    print(OrderId)

    loginPage=LoginPage(browserInstance)
    loginPage.navigate()
    dashboardPage = loginPage.login(emailId,password)
    orderHistoryPage=dashboardPage.selectOrderNavLink()
    orderDetailsPage=orderHistoryPage.selectOrder(OrderId)
    orderDetailsPage.verifyOrderMessage()