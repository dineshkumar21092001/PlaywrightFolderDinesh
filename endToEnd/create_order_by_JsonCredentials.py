import json

from playwright.sync_api import Playwright

with open('endToEnd/Credentials.json') as f:
    file_data = json.load(f)
    userCredentials = file_data["userCredentials"][0]

def getToken(playwright: Playwright):
    api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
    response = api_request_context.post("api/ecom/auth/login",data={"userEmail": userCredentials["email"],"userPassword": userCredentials["password"]})
    return response.json()["token"]

orderPayload={"orders": [{"country": "India", "productOrderedId": "6960eae1c941646b7a8b3ed3"}]}

def test_createOrder(playwright:Playwright):
    token = getToken(playwright)
    api_request_context= playwright.request.new_context(base_url="https://rahulshettyacademy.com")
    response=api_request_context.post("api/ecom/order/create-order", data=orderPayload, headers={"Content-Type": "application/json", "Authorization": token})
    OrderId=response.json()['productOrderId']
    print(f"Token: {token}")
    print(f"OrderId: {OrderId}")
    return OrderId

