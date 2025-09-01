# -*- coding: utf-8 -*-
# @Time : 2025/8/29
# @Author : ruanyf1
from playwright.async_api import Page

from base.BasePage import BasePage


class AnYuanSearch(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    def create_anyuan(self, newPage: Page) -> Page:
        """
        创建二手案源
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as page_info:
            newPage.get_by_text("创建二手案源").click()
        anyuanPage = page_info.value
        self.check_page(anyuanPage)
        return anyuanPage

    def edit_anyuan(self, newPage: Page, propertyNo: str):
        """
        编辑二手案源
        :param newPage:
        :return:
        """
        newPage.pause()
        newPage.get_by_placeholder("请输入房源编号获取房源信息").click()
        newPage.get_by_placeholder("请输入房源编号获取房源信息").fill(propertyNo)
        newPage.get_by_role("button", name="获取房源").click()
        newPage.get_by_label("是否第三方：").locator("label").filter(has_text="否").locator("span").nth(1).click()
        newPage.get_by_label("是否有内购：").locator("label").filter(has_text="否").locator("span").nth(1).click()
        newPage.get_by_role("button", name="确定").click()
        newPage.get_by_role("button", name="完成").click()
        wujie_frame = newPage.frame_locator("wujie-app")
        trade_no_cn = wujie_frame.locator("div:contains('交易编号')").text_content().strip()
        trade_no = trade_no_cn[5:]
        print(trade_no)
        self.close_page(newPage)
