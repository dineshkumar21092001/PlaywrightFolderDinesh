
from pageObjects.orderHistoryPage import OrderHistoryPage


class DashBoardPage:
    def __init__(self,page):
        self.page = page

    def selectOrderNavLink(self):
        self.page.get_by_role("button",name="ORDERS").click()
        orderHistoryPage=OrderHistoryPage(self.page)
        return orderHistoryPage



