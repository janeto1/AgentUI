# -*- coding: utf-8 -*-
# @Time : 2024/4/15 23:08
# @Author : ruanyf1
from playwright.sync_api import Page, Locator

from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class AllEstates(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def click_estate_title(self, ) -> None:
        """
        点击楼盘管理菜单
        :return:
        """
        self.page.get_by_role("link", name="楼盘管理").click()

    @UIlogging
    def click_btn_assgin(self, ) -> Page:
        """
        点击分配责任人打开新页面
        """
        with self.page.expect_popup() as newPage:
            self.page.locator("xpath=//span[text()='责任人分配']").first.click()
        return newPage.value

    @UIlogging
    def select_all_building(self, page: Page) -> None:
        """
        在新的页面选择全部楼栋
        :param page:
        :return:
        """
        page.locator("xpath=//tbody/tr[1]//span[@class='el-checkbox__inner']").first.click()
        page.get_by_role("button", name="下一步").click()

    @UIlogging
    def select_main(self, page: Page, agentName: str) -> None:
        """
        选择主负责人
        :param page:
        :return:
        """
        page.locator("label").filter(has_text="仅设置“责任人”").click()
        page.get_by_label("责任人分配(店组内楼栋和室号分配)").get_by_role("button", name="下一步").click()
        page.get_by_role("radio", name=agentName).click()

    @UIlogging
    def select_sub(self, page: Page, agentName: str) -> None:
        """
        选择辅助人
        :param page:
        :return:
        """
        page.locator("label").filter(has_text="仅设置“辅助人”").click()
        page.get_by_label("责任人分配(店组内楼栋和室号分配)").get_by_role("button", name="下一步").click()
        page.get_by_role("radio", name=agentName).click()

    @UIlogging
    def select_main_sub(self, page: Page, mainName: str, subName: str) -> None:
        """
        设置主负责人+辅助人
        :param page:
        :return:
        """
        page.locator("label").filter(has_text="同时设置“责任人”、“辅助人”").click()
        page.get_by_label("责任人分配(店组内楼栋和室号分配)").get_by_role("button", name="下一步").click()
        page.get_by_role("radio", name=mainName).first.click()
        page.get_by_role("radio", name=subName).nth(1).click()

    @UIlogging
    def submit_form(self, page: Page) -> None:
        """
        提交表单
        :return:
        """
        page.get_by_role("button", name="下一步").click()
        page.get_by_role("button", name="提交").click()
        page.close()

    @UIlogging
    def assgin_sucess_title(self, ) -> Locator:
        return self.page.get_by_role("tab", name="我的责任盘")
