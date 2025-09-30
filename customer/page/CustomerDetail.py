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

    @UIlogging
    def manager_customer_detail_follow(self, newPage: Page):
        """
        房源详情跟进
        :param newPage:
        :return:
        """
        newPage.locator("li").filter(has_text="添加跟进").click()
        newPage.get_by_role("radio", name="动作").click()
        newPage.locator("label").filter(has_text="新增回访").click()
        newPage.get_by_role("radio", name="去电").click()
        newPage.locator("label").filter(has_text="开发").click()
        newPage.get_by_text("拨打", exact=True).click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="取消").click()

    from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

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
