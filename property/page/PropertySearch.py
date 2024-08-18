# -*- coding: utf-8 -*-
# @Time : 2024/5/14 11:02
# @Author : ruanyf1
import re
from playwright.async_api import Page
from playwright.sync_api import Locator
from property.page.ServerApi import ServerApi
from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging

"""
房源列表
"""


class PropertySearch(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def click_property_title(self, menu: str) -> None:
        """
        点击页面顶部/左侧菜单
        :return:
        """
        self.page.get_by_text(menu).click()

    @UIlogging
    def select_all_property(self, index: int) -> None:
        """
        选择全部房源菜单
        :param index: index=0 二手全部房源 index=1 租赁全部房源
        :return:
        """
        self.page.get_by_role("menuitem", name="全部房源").nth(index).click()

    @UIlogging
    def select_invalid_property(self, ) -> None:
        """
        二手筛选无效房源+划盘内+无电话
        :return:
        """
        # self.page.pause()
        self.page.wait_for_timeout(timeout=2000)
        # self.page.wait_for_selector("xpath=//span[contains(text(),'状态')]", timeout=2000)
        # self.page.get_by_role("button", name="重置").click()
        self.page.get_by_role("button", name="状态 ").click()
        self.page.locator("div").filter(has_text=re.compile(r"^无效$")).nth(2).click()
        self.page.get_by_role("button", name="电话状态 ").click()
        self.page.get_by_text("无号码").click()
        self.page.get_by_role("button", name="划盘情况 ").click()
        self.page.get_by_text("划盘内").click()
        self.page.get_by_role("button", name="搜索").click()

    @UIlogging
    def select_my_property(self, ) -> None:
        """
        房源管理-二手房源-我的房源
        :return:
        """
        # self.page.pause()
        self.page.get_by_text("房源管理").click()
        self.page.get_by_role("menuitem", name="我的房源").click()

    @UIlogging
    def select_property_byNo(self, propertyEfftiveNo: str) -> None:
        """
        我的房源-根据房源编号查询
        :param newPage:
        :param propertyEfftiveNo:
        :return:
        """
        self.page.get_by_text("房源管理").click()
        self.page.get_by_role("menuitem", name="我的房源").click()
        self.page.get_by_placeholder("房源编号").click()
        self.page.get_by_placeholder("房源编号").fill(propertyEfftiveNo)
        self.page.get_by_role("button", name="搜索").click()

    @UIlogging
    def select_property_isVerify(self, propertyEfftiveNo: str) -> Locator:
        """
        我的房源-根据房源编号查询+验真
        :param newPage:
        :param propertyEfftiveNo:
        :return:
        """
        self.page.get_by_text("房源管理").click()
        self.page.get_by_role("menuitem", name="我的房源").click()
        self.page.get_by_placeholder("房源编号").click()
        self.page.get_by_placeholder("房源编号").fill(propertyEfftiveNo)
        self.page.get_by_text("展开").click()
        self.page.get_by_role("button", name="验真 ").click()
        self.page.locator("#el-popover-7520").get_by_text("已验真").click()
        self.page.get_by_role("button", name="搜索").click()
        return self.page.locator("#listWrapper")

    @UIlogging
    def select_noEntrust_property(self, ) -> None:
        """
        我的房源选择无委托房源
        :return:
        """
        self.page.get_by_text("展开").click()
        self.page.get_by_role("button", name="委托 ").click()
        self.page.locator("div").filter(has_text=re.compile(r"^无委托$")).nth(2).click()
        self.page.get_by_role("button", name="搜索").click()

    @UIlogging
    def choice_first_property(self, ) -> Page:
        """
        选择列表第一套房源，并打开房源详情
        :return:
        """
        with self.page.expect_popup() as newPage:
            self.page.locator("css=#listWrapper section").get_by_role("img").first.click()
        return newPage.value

    @UIlogging
    def api_property_search(self, headers: dict, roomNo: str) -> dict:
        api = ServerApi()
        newProperty = api.property_search(headers=headers, tradeType=1, roomNo=roomNo)
        return newProperty
