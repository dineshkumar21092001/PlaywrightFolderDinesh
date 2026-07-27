import pytest
from playwright.sync_api import Page, expect

from pageObjects.orderDetailsPage import OrderDetailsPage


class OrderHistoryPage:

    def __init__(self, page:Page):
        self.page = page

    def selectOrder(self,orderId):
        expect(self.page.get_by_text(f"{orderId}")).to_be_visible()
        print("mennachi-------------------------------------")
        row=self.page.locator("tr").filter(has_text=orderId)
        row.get_by_role("button",name="View").click()
        orderDetailsPage =OrderDetailsPage(self.page)
        return orderDetailsPage
