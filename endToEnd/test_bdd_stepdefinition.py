
import pytest
from pytest_bdd import scenarios ,given,when,parsers,then

from create_order_by_CucumberCredentials import orderItem
from pageObjects.loginPage import LoginPage

scenarios("C:/Users/Dineshkumar/Desktop/PythonAll/PlaywrightFolderDinesh/endToEnd/features/orderTransaction.feature")

@pytest.fixture()
def shared_data():
    return {}

@given(parsers.parse('Place the order with {email} and {password}'))
def palce_the_order(playwright,shared_data,email,password):
    orderItm = orderItem()
    OrderId = orderItm.createOrder(playwright, email, password)
    shared_data['orderId'] = OrderId

@given(parsers.parse('User is on the landing page'))
def Navigate_to_loginpage(browserInstance,shared_data):
    loginPage = LoginPage(browserInstance)
    loginPage.navigate()
    shared_data["loginPage"]=loginPage

@when(parsers.parse('login to portal with {email} and {password}'))
def login_page(email,password,shared_data):
    loginPage=shared_data["loginPage"]
    dashboardPage = loginPage.login(email, password)
    shared_data["dashboardPage"] = dashboardPage

@when(parsers.parse('navigate to Orderpage'))
def navigate_to_orderpage(shared_data):
    dashboardPage=shared_data["dashboardPage"]
    orderHistoryPage = dashboardPage.selectOrderNavLink()
    shared_data["orderHistoryPage"] = orderHistoryPage

@when(parsers.parse('select the orderId'))
def filter_the_orderID(shared_data):
    orderHistoryPage=shared_data["orderHistoryPage"]
    OrderId=shared_data['orderId']
    orderDetailsPage = orderHistoryPage.selectOrder(OrderId)
    shared_data["orderDetailsPage"] = orderDetailsPage

@then(parsers.parse('order message is successfully displayed'))
def order_message_successfully_diplayed(shared_data):
    orderDetailsPage=shared_data["orderDetailsPage"]
    orderDetailsPage.verifyOrderMessage()