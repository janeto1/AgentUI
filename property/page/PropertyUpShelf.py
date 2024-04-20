# -*- coding: utf-8 -*-
# @Time : 2024/4/16 15:33
# @Author : ruanyf1
"""
房源上架（买卖/租赁）
"""
import re

from playwright.sync_api import Page, Locator

from utils.LoggerDecorator import UIlogging


class PropertyUpShelf:
    def __init__(self, page: Page):
        self.page = page

    @UIlogging
    def click_property_title(self, ) -> None:
        """
        点击页面顶部房源菜单
        :return:
        """
        self.page.get_by_role("link", name="房源").click()

    @UIlogging
    def select_invalid_property(self, ) -> None:
        """
        二手筛选无效房源+划盘内+无电话
        :return:
        """
        self.page.get_by_role("tab", name="全部房源").click()
        self.page.get_by_role("button", name="状态 ").click()
        self.page.locator("div").filter(has_text=re.compile(r"^无效$")).nth(2).click()
        self.page.get_by_role("button", name="电话状态 ").click()
        self.page.get_by_text("无号码").click()
        self.page.get_by_role("button", name="划盘情况 ").click()
        self.page.get_by_text("划盘内").click()
        self.page.get_by_placeholder("楼盘名称/楼盘地址").click()
        self.page.get_by_placeholder("楼盘名称/楼盘地址").fill("万科朗润园")
        self.page.get_by_text("万科朗润园", exact=True).nth(1).click()
        self.page.get_by_role("button", name="搜索").click()

    @UIlogging
    def choice_first_property(self, ) -> Page:
        """
        选择第一条房源
        :return:
        """
        with self.page.expect_popup() as newPage:
            self.page.locator("css=#listWrapper section").get_by_role("img").first.click()
        return newPage.value

    @UIlogging
    def property_phone_manage(self, newPage: Page) -> None:
        """
        房源电话管理
        :return:
        """
        newPage.get_by_text("房源维护").click()
        newPage.get_by_text("房源电话管理").click()
        newPage.get_by_role("button", name="增加新联系人").click()
        newPage.locator("div").filter(has_text=re.compile(r"^联系人：$")).get_by_placeholder("请输入").click()
        newPage.locator("div").filter(has_text=re.compile(r"^联系人：$")).get_by_placeholder("请输入").fill("测试")
        newPage.get_by_placeholder("位手机号码").click()
        newPage.get_by_placeholder("位手机号码").fill("18501799722")
        newPage.locator("//label[contains(text(),'标签')]/following-sibling::div//input[@placeholder='请选择']").click()
        newPage.locator("li").filter(has_text=re.compile(r"^业主$")).click()
        newPage.get_by_role("button", name="保存").click()
        newPage.get_by_role("button", name="关闭").click()

    @UIlogging
    def sale_property_upshelf(self, newPage: Page) -> Page:
        """
        出售房源 上架
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as upShelfPage:
            newPage.get_by_text("出售上架").click()
        return upShelfPage.value

    @UIlogging
    def fill_property_upshelf(self, newPage: Page) -> None:
        """
        提交上架房源信息
        :param newPage:
        :return:
        """
        newPage.get_by_placeholder("请选择登盘号码").click()
        newPage.locator("ul").filter(has_text="测试 185****").click()
        newPage.get_by_placeholder("请选择来源").click()
        newPage.locator("li").filter(has_text="驻守").click()
        newPage.get_by_placeholder("挂牌价格(6位以内正整数)").click()
        newPage.get_by_placeholder("挂牌价格(6位以内正整数)").fill("200")
        newPage.get_by_placeholder("售底价(6位以内正整数)").click()
        newPage.get_by_placeholder("售底价(6位以内正整数)").fill("200")
        newPage.get_by_role("button", name="提交").click()
        newPage.get_by_role("dialog").get_by_role("button", name="提交").click()

    @UIlogging
    def check_sucess_submit(self, newPage: Page) -> Locator:
        """
        校验流程是否提交成功
        :return:
        """
        newPage.get_by_text("出售上架").click()
        return newPage.locator(".el-message__content")
