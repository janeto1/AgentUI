# -*- coding: utf-8 -*-
# @Time : 2025/8/20
# @Author : ruanyf1
import re
import time
from playwright.async_api import Page, Locator
from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging

"""
经纪人首页
"""


class HomePage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def home_pop_close(self, newPage: Page) -> None:
        """
        经纪人空间首页弹框全部关闭
        :param newPage:
        :return:
        """
        # 关闭周二
        self.close_duty_popup(newPage)
        # 关闭弹框
        self.close_popup(newPage, "Close")
        try:
            banner = self.page.get_by_role("banner")
            if banner.count() > 0:
                know_button = banner.get_by_text("我知道了")
                if know_button.count() > 0:
                    know_button.click()
        except:
            pass

    @UIlogging
    def manager_home_pop_close(self, newPage: Page) -> None:
        """
        经纪人空间首页弹框全部关闭
        :param newPage:
        :return:
        """
        self.close_popup(newPage, "Close")

    @UIlogging
    def open_flow_center(self, newPage: Page, list_name: str) -> Page:
        """
        点击首页流程，打开流程中心
        :param newPage:
        :param list_name:
        :return:
        """
        newPage.locator("xpath=//*[@id='app']//div[contains(text(),'流程')]").click()
        with self.page.expect_popup() as page_info:
            self.page.get_by_text(list_name).click()
            flowSearchPage = page_info.value
        self.check_page(flowSearchPage)
        return flowSearchPage
