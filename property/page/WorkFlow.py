# -*- coding: utf-8 -*-
# @Time : 2024/4/16 22:06
# @Author : ruanyf1
import re

from playwright.sync_api import Page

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
    def search_todo_flow_common(self, newPage: Page) -> Page:
        """
        查询我的待办并点击第一条
        :param newPage:
        :return:
        """
        newPage.locator("div").filter(has_text=re.compile(r"^申请人：$")).get_by_role("textbox").click()
        newPage.locator("div").filter(has_text=re.compile(r"^申请人：$")).get_by_role("textbox").fill("朱佳怡")
        newPage.locator("div").filter(has_text=re.compile(r"^流程摘要：$")).get_by_role("textbox").click()
        newPage.locator("div").filter(has_text=re.compile(r"^流程摘要：$")).get_by_role("textbox").fill("交易类型:出售")
        newPage.get_by_role("button", name="搜索").click()
        # newPage.pause()
        with newPage.expect_popup() as flowDetailPage:
            newPage.locator("xpath=//tbody/tr/td[1]").first.click()
        return flowDetailPage.value

    @UIlogging
    def submit_flow_upshelf(self, newPage: Page) -> None:
        """
        店长上架审核
        :param newPage:
        :return:
        """
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("button", name="拨打").click()
        newPage.locator("section div").filter(has_text="即将呼叫").nth(1).click()
        newPage.get_by_placeholder("请填写本次上架跟进内容,上架后会生成一条跟进记录").click()
        newPage.get_by_placeholder("请填写本次上架跟进内容,上架后会生成一条跟进记录").fill("测试测试测试测试")
        newPage.get_by_role("radio", name="通过").click()
        newPage.get_by_placeholder("请填写审批意见").click()
        newPage.get_by_placeholder("请填写审批意见").fill("测试测试测试测试")
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def close_flow_page(self, newPage: Page) -> None:
        newPage.close()
