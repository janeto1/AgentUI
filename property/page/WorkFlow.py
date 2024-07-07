# -*- coding: utf-8 -*-
# @Time : 2024/4/16 22:06
# @Author : ruanyf1
import re
import time

from playwright.sync_api import Page
from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class WorkFlow(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def home_position(self, ) -> Page:
        """
        经纪人空间首页流程入口
        """
        with self.page.expect_popup() as flowPage:
            self.page.locator("xpath=//span[contains(text(),'待我处理流程')]").first.click()
        return flowPage.value

    @UIlogging
    def search_todo_flow_common(self, newPage: Page, flowUser: str, flowMsg: str) -> Page:
        """
        根据申请人、流程摘要查询第一条待办流程
        :param newPage:
        :param flowUser:
        :param flowMsg:
        :return:
        """
        newPage.locator("div").filter(has_text=re.compile(r"^申请人：$")).get_by_role("textbox").click()
        newPage.locator("div").filter(has_text=re.compile(r"^申请人：$")).get_by_role("textbox").fill(flowUser)
        newPage.locator("div").filter(has_text=re.compile(r"^流程摘要：$")).get_by_role("textbox").click()
        newPage.locator("div").filter(has_text=re.compile(r"^流程摘要：$")).get_by_role("textbox").fill(flowMsg)
        newPage.get_by_role("button", name="搜索").click()
        with newPage.expect_popup() as flowDetailPage:
            newPage.locator("xpath=//tbody/tr/td[1]").first.click()
        return flowDetailPage.value

    @UIlogging
    def submit_flow_upshelf(self, newPage: Page) -> None:
        """
        店长上架审批
        :param newPage:
        :param headers:
        :param roomNo:
        :return: 返回房源列表
        """
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("button", name="拨打").click()
        newPage.locator(".key-entrustment > div:nth-child(3)").click()
        newPage.get_by_placeholder("请填写本次上架跟进内容,上架后会生成一条跟进记录").click()
        newPage.get_by_placeholder("请填写本次上架跟进内容,上架后会生成一条跟进记录").fill(
            "上架成功，自动化测试流程上架成功，自动化测试流程上架成功，自动化测试流程上架成功，自动化测试流程")
        newPage.get_by_role("radio", name="通过").click()
        newPage.get_by_placeholder("请填写审批意见").click()
        newPage.get_by_placeholder("请填写审批意见").fill(
            "上架成功，自动化测试流程上架成功，自动化测试流程上架成功，自动化测试流程上架成功，自动化测试流程")
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def submit_common_entrust(self, newPage: Page, role: str) -> None:
        """
        店长审核一般委托(不区分一般委托和VIP委托)
        :param newPage:
        :return:
        """
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("radio", name="通过").click()
        newPage.get_by_placeholder("请填写审批意见").click()
        newPage.get_by_placeholder("请填写审批意见").fill(f"{role}信息审核通过")
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def manager_flow_center(self, propertyEfftiveNo: str) -> Page:
        """
        管理后台-流程中心
        :param newPage:
        :return:
        """
        self.page.locator("#app div").filter(has_text="流程中心").click()
        self.page.get_by_role("menuitem", name="待我处理").click()
        self.page.wait_for_timeout(1000)
        self.page.get_by_placeholder("请输入流程摘要").click()
        self.page.get_by_placeholder("请输入流程摘要").fill(propertyEfftiveNo)
        self.page.wait_for_timeout(1000)
        self.page.get_by_role("button", name=" 查询").click()
        self.page.wait_for_timeout(1000)
        with self.page.expect_popup() as flowDetailPage:
            self.page.locator("xpath=//tbody/tr/td[1]").first.click()
        return flowDetailPage.value

    @UIlogging
    def manager_submit_entrust(self, newPage: Page, role: str) -> None:
        """
         管理后台审核一般委托(不区分一般委托和VIP委托)
        :param newPage:
        :return:
        """
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("radio", name="通过").click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("textbox", name="请填写审批意见").click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("textbox", name="请填写审批意见").fill(f"{role}流程审核通过")
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="提交").click()
        self.wait_for_alert(newPage, '提交成功')  # 等待流程页面提交成功

    @UIlogging
    def close_flow_page(self, newPage: Page) -> None:
        newPage.close()
