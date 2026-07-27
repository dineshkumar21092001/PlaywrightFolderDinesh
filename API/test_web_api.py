import time

from playwright.sync_api import Playwright, Page

from API.apiBase import APiUtils



def test_e2e_web_api(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page=context.new_page()

    #create order -> orderId
    api_utils=APiUtils()
    api_utils.createOrder(playwright)

    #login
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("textbox", name="email").fill("dinesh200109@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("1234567890")
    page.get_by_role("button", name="login").click()

    #intercepting response by fulfilling fake response
    def intercept_response(route):
        route.fulfill(
            json = fakePayloadOrderResponse
        )
    fakePayloadOrderResponse = {"data": [],"message":"No Orders"}
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*",intercept_response)
    #orders page -> Order is present
    page.get_by_role("button", name="orders").click()



    time.sleep(3)

def test_intercept_by_continue_method_for_security(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("textbox", name="email").fill("dinesh200109@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("1234567890")
    page.get_by_role("button", name="login").click()
    page.get_by_role("button", name="orders").click()
    def intercept_response_Continue(route):
        route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6a342b2417ee3e78baeb9d13")

    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*",intercept_response_Continue)
    page.get_by_role("button", name="view").first.click()

    time.sleep(3)

    # intercepting response by continue method by passing order id of other user