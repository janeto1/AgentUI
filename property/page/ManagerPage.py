# -*- coding: utf-8 -*-
# @Time : 2024/8/11 10:53
# @Author : ruanyf1
from playwright.async_api import Page
from base.BasePage import BasePage
from property.page.ServerApi import ServerApi
from utils.LoggerDecorator import UIlogging

"""
房源详情
"""


class ManagerPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.api = ServerApi()

    @UIlogging
    def confirm_picture_task(self, propertyEfftiveNo: str) -> str:
        """
        摄影师确认任务
        :param newPage:
        :return:
        """
        self.page.locator("#app div").filter(has_text="业务管理").click()
        self.page.get_by_role("menuitem", name="VR管理").click()
        self.page.get_by_placeholder("请输入房源编号").click()
        self.page.get_by_placeholder("请输入房源编号").fill(propertyEfftiveNo)
        self.page.get_by_role("button", name=" 查询").click()
        self.page.get_by_role("button", name="确认").first.click()
        vrLoc = "xpath=//tbody/tr[1]/td[1]/div[@class='cell']"
        vrCode = self.get_text(vrLoc)
        return vrCode



    def api_vr_confirm(self, vrcode) -> None:
        """
        vr摄影师任务回传
        :param vrcode:
        :return:
        """
        self.page.wait_for_timeout(timeout=2000)
        self.api.vr_task_status(vrcode)

    @UIlogging
    def logout_manager(self, ) -> None:
        """
        退出管理后台登录
        :return:
        """
        self.page.locator("xpath=//li[@class='submenu el-submenu']").click()
        self.page.get_by_role("menuitem", name="退出").click()
        self.page.get_by_role("button", name="确定").click()
