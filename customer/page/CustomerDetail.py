# -*- coding: utf-8 -*-
# @Time : 2025/9/10
# @Author : ruanyf1
from playwright.async_api import Page

from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class CustomerDetail(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def customer_detail_follow(self, newPage: Page):
        """
        房源详情跟进
        :param newPage:
        :return:
        """
        newPage.get_by_text("添加跟进").click()
        newPage.get_by_role("radio", name="动作").click()
        newPage.locator("label").filter(has_text="新增回访").click()
        newPage.get_by_role("radio", name="去电").click()
        newPage.locator("label").filter(has_text="开发").click()
        newPage.get_by_role("definition").locator("i").first.click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="取消").click()
