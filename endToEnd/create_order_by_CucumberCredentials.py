from playwright.sync_api import Playwright


class orderItem:
    def __init__(self):
        self.orderPayload = {"orders": [{"country": "India", "productOrderedId": "6960eae1c941646b7a8b3ed3"}]}

    def getToken(self,playwright: Playwright, emailId, password):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("api/ecom/auth/login",
                                            data={"userEmail": emailId, "userPassword": password})
        return response.json()["token"]


    def createOrder(self,playwright: Playwright,emailId,password):
        token = self.getToken(playwright,emailId,password)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("api/ecom/order/create-order", data=self.orderPayload,
                                            headers={"Content-Type": "application/json", "Authorization": token})
        OrderId = response.json()['orders']
        print(f"Token: {token}")
        print(f"OrderId: {OrderId}")
        return OrderId[0]

