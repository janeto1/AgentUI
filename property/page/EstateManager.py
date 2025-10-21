# -*- coding: utf-8 -*-
# @Time : 2025/9/5
# @Author : ruanyf1
from playwright.async_api import Page

from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class EstateManager(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # self.api = ServerApi()

    @UIlogging
    def open_estate_manager(self):
        """
        打开楼盘管理(管理后台)
        :return:
        """
        estateManLoc = self.page.locator("#app div").filter(has_text="楼盘管理")
        estateManLoc.wait_for(state="visible", timeout=2000)
        estateManLoc.click()

    @UIlogging
    def my_responsibility(self):
        """
        我的责任盘
        :return:
        """
        self.page.wait_for_load_state(state="networkidle")
        estateManLoc = self.page.get_by_text("楼盘管理")
        estateManLoc.wait_for(state="visible", timeout=2000)
        estateManLoc.click()

    @UIlogging
    def chocie_first_estate(self, channel: str) -> Page:
        """
        打开第一个楼盘详情
        :param channel: agent/manager
        :return:
        """
        xpath_map = {
            "manager": "//div[@class='flex-justify-between']//div[@class='flex-justify-flex-start']/span[2]",
            "agent": "//div[@class='flex-justify-flex-start']//div[@class='flex-justify-flex-start']/span[2]"
        }
        xpath = xpath_map.get(channel, "")

        estateLoc = self.page.locator(xpath)
        with self.page.expect_popup() as page_info:
            estateLoc.first.click()
        estatePage = page_info.value
        return estatePage
