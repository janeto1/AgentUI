# -*- coding: utf-8 -*-
# @Time : 2025/9/10
# @Author : ruanyf1
import logging

from playwright.async_api import Page

from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class CustomerDetail(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def customer_detail_follow(self, newPage: Page) -> str:
        """
        客源详情跟进
        :param newPage:
        :return:
        """

        newPage.get_by_text("添加跟进").click()
        newPage.locator("#customer-follow-dialog").get_by_text("电话管理").click()
        newPage.get_by_role("button", name="关闭").click()

        newPage.get_by_text("真实号码").first.click()
        # 等待文本内容更新
        self.page.wait_for_timeout(500)
        phoneNumLoc = newPage.locator("xpath=//dd/span")
        phoneNum = phoneNumLoc.first.text_content()

        newPage.locator("label").filter(has_text="剖析客需").click()
        newPage.locator("dl i").nth(1).click()

        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="取消").click()
        return phoneNum

    @UIlogging
    def which_type_for_customer(self, newPage: Page):
        """
        区分客源类型
        :param newPage:
        :return:
        """
        logger = logging.getLogger(__name__)
        try:
            typeName = "未知"

            buy_locator = newPage.locator("button", has_text="求购")
            try:
                buy_locator.first.wait_for(timeout=1000)  # 等待至少一个匹配项出现
                typeName = "求购"
            except Exception:
                pass

                rent_locator = newPage.locator("button", has_text="求租")
            try:
                rent_locator.first.wait_for(timeout=1000)
                typeName = "求租"
            except Exception:
                pass

            return typeName

        except Exception as e:
            logger.debug(f"检查元素存在性时发生异常: {e}")
            return typeName
