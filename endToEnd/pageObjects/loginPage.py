
from pageObjects.dashboardPage import DashBoardPage


class LoginPage:
    def __init__(self,page):
        self.page=page

    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def login(self,emailId,password):
        self.page.get_by_placeholder("email@example.com").fill(emailId)
        self.page.get_by_placeholder("enter your passsword").fill(password)
        self.page.get_by_role("button", name="Login").click()
        dashboardPage = DashBoardPage(self.page)
        return dashboardPage
