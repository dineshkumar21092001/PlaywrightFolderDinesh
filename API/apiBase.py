from playwright.sync_api import Playwright

ordersPayload = {"orders": [{"country": "India", "productOrderedId": "6960eae1c941646b7a8b3ed3"}]}


class APiUtils:

    def getToken(self, playwright: Playwright,user_credentials):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("api/ecom/auth/login", data={
            "userEmail": user_credentials["email"], "userPassword": user_credentials["password"]
        })
        return response.json()["token"]

    def createOrder(self, playwright: Playwright,user_credentials):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("api/ecom/order/create-order", data=ordersPayload,
                                            headers={
                                                "Authorization": f"{self.getToken(playwright,user_credentials)}",
                                                "Content-Type": "application/json"}
                                            )
        print(response.json())



