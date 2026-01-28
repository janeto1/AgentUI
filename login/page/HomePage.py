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
    def open_flow_center(self, newPage: Page, list_name: str) -> Page:
        """
        点击首页流程，打开流程中心
        :param newPage:
        :param list_name:
        :return:
        """
        # 兼容新首页
        # newPage.locator("xpath=//*[@id='app']//div[contains(text(),' 流程')]").click()
        newPage.locator("#app li").filter(has_text="流程").get_by_role("img").click()
        with self.page.expect_popup() as page_info:
            self.page.get_by_text(list_name).click()
            flowSearchPage = page_info.value
        self.check_page(flowSearchPage)
        return flowSearchPage

    @UIlogging
    def write_board(self, newPage: Page, content: str):
        """
        白板点击检查
        :param newPage:
        :return:
        """
        newPage.get_by_role("textbox", name="请选择").first.click()
        if content == "自定义":
            newPage.get_by_text(content, exact=True).click()
        else:
            newPage.get_by_text(content, exact=True).nth(1).click()

    @UIlogging
    def write_board_manager(self, newPage: Page, content: str):
        """
        管理后台白板点击检查
        :param newPage:
        :return:
        """
        newPage.get_by_role("textbox", name="请选择").first.click()
        newPage.get_by_text(content, exact=True).click()

    @UIlogging
    def write_board_manager_match(self, newPage: Page, content: str):
        """
        管理后台白板点击检查 - 模糊
        :param newPage:
        :return:
        """
        newPage.get_by_role("textbox", name="请选择").click()
        newPage.locator("li").filter(has_text=re.compile(f"^{content}$")).click()

    @UIlogging
    def home_keyword_exact(self, newPage: Page, tab_name: str):
        """
        精确搜索关键词：业绩、商机、权益、责任
        :param newPage:
        :param tab_name:
        :return:
        """
        newPage.get_by_text(tab_name, exact=True).click()

    @UIlogging
    def home_keyword_match(self, newPage: Page, tab_name: str):
        """
        模糊搜索关键词：业绩排名
        :param newPage:
        :param tab_name:
        :return:
        """
        newPage.get_by_text(tab_name, exact=False).first.click()

    @UIlogging
    def home_newpage(self, newPage: Page, tab_name: str):
        """
        精确匹配：考勤、积分
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as page_info:
            newPage.get_by_text(tab_name, exact=True).first.click()
        homeNewPage = page_info.value
        homeNewPage.wait_for_load_state("networkidle")  # 等待页面加载完成
        return homeNewPage

    @UIlogging
    def home_newpage_match(self, newPage: Page, tab_name: str):
        """
        模糊匹配：积分
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as page_info:
            newPage.get_by_text(tab_name, exact=False).first.click()
        homeNewPage = page_info.value
        return homeNewPage

    @UIlogging
    def home_group_board(self, newPage: Page):
        """
        管理后台- 店组下钻
        :return:
        """
        # 总监肯定会存在组，如果没有组可直接报错
        groupLoc = newPage.get_by_role("cell", name=re.compile(r".*）人$")).locator("div")
        groupLoc.first.wait_for(state="visible", timeout=2000)
        groupLoc.first.click()
