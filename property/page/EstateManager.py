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
    def my_responsibility(self):
        """
        我的责任盘
        :return:
        """
        estateManLoc = self.page.get_by_text("楼盘管理")
        estateManLoc.wait_for(state="visible", timeout=2000)
        estateManLoc.click()

    @UIlogging
    def chocie_first_estate(self, ) -> Page:
        """
        选择第一个楼盘,并打开详情
        :return:
        """
        estateLoc = self.page.locator(
            "xpath=//div[@class='flex-justify-flex-start']//div[@class='flex-justify-flex-start']/span[2]")
        with self.page.expect_popup() as page_info:
            estateLoc.first.click()
        estatePage = page_info.value
        return estatePage
