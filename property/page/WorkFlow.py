# -*- coding: utf-8 -*-
# @Time : 2024/4/16 22:06
# @Author : ruanyf1
import re
import time

from playwright.sync_api import Page
from property.page.ServerApi import ServerApi
from utils.LoggerDecorator import UIlogging


class WorkFlow:

    def __init__(self, page: Page):
        self.page = page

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
        # newPage.pause()

        newPage.locator("div").filter(has_text=re.compile(r"^申请人：$")).get_by_role("textbox").click()
        newPage.locator("div").filter(has_text=re.compile(r"^申请人：$")).get_by_role("textbox").fill(flowUser)
        newPage.locator("div").filter(has_text=re.compile(r"^流程摘要：$")).get_by_role("textbox").click()
        newPage.locator("div").filter(has_text=re.compile(r"^流程摘要：$")).get_by_role("textbox").fill(flowMsg)
        newPage.get_by_role("button", name="搜索").click()
        with newPage.expect_popup() as flowDetailPage:
            newPage.locator("xpath=//tbody/tr/td[1]").first.click()
        return flowDetailPage.value

    @UIlogging
    def submit_flow_upshelf(self, newPage: Page, headers: dict, roomNo: str) -> None:
        """
        店长上架审核
        :param newPage:
        :return:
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
        newPage.wait_for_timeout(2000)  # 等待页面提价成功及数据回写

        api = ServerApi()
        newProperty = api.property_search(newpage=newPage, headers=headers, tradeType=1, roomNo=roomNo)
        return newProperty

    @UIlogging
    def submit_common_entrust(self, newPage: Page) -> None:
        """
        店长审核一般委托
        :param newPage:
        :return:
        """
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("radio", name="通过").click()
        newPage.get_by_placeholder("请填写审批意见").click()
        newPage.get_by_placeholder("请填写审批意见").fill("店长信息审核通过")
        newPage.get_by_role("button", name="提交").click()
        newPage.wait_for_timeout(1000)

    @UIlogging
    def close_flow_page(self, newPage: Page) -> None:
        newPage.close()
