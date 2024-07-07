# -*- coding: utf-8 -*-
# @Time : 2024/4/16 22:04
# @Author : ruanyf1
import re
import time

from playwright.async_api import Page, Locator

from base.BasePage import BasePage
from property.page.ServerApi import ServerApi
from utils.LoggerDecorator import UIlogging

"""
房源详情
"""


class PropertyDetail(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.api = ServerApi()

    @UIlogging
    def property_phone_manage(self, newPage: Page, phone: str) -> None:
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
        newPage.get_by_placeholder("位手机号码").fill(phone)
        newPage.locator("//label[contains(text(),'标签')]/following-sibling::div//input[@placeholder='请选择']").click()
        newPage.locator("li").filter(has_text=re.compile(r"^业主$")).click()
        newPage.get_by_role("button", name="保存").click()
        newPage.get_by_role("button", name="关闭").click()

    @UIlogging
    def api_scan_detail(self,  headers: dict, roomNo: str) -> dict:
        """
        返回扫盘详情接口
        """
        scanDetail = self.api.property_scan_detail(headers=headers, roomNo=roomNo)
        return scanDetail.get('data')

    @UIlogging
    def sale_property_upshelf(self, menu: str, newPage: Page) -> Page:
        """
        出售房源 上架
        :param menu: 选择菜单
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as upShelfPage:
            newPage.get_by_text(menu).click()
        return upShelfPage.value

    @UIlogging
    def submit_property_upshelf(self, tradeType: str, newPage: Page) -> None:
        """
        提交上架房源信息
        :param newPage:
        :return:
        """
        # newPage.pause()
        newPage.get_by_placeholder("请选择登盘号码").click()
        newPage.locator("ul").filter(has_text="测试 185****").click()
        newPage.get_by_placeholder("请选择来源").click()
        newPage.locator("li").filter(has_text="驻守").click()
        newPage.get_by_placeholder("挂牌价格(6位以内正整数)").click()
        newPage.get_by_placeholder("挂牌价格(6位以内正整数)").fill("200")
        if tradeType == 'sale':
            newPage.get_by_placeholder("售底价(6位以内正整数)").click()
            newPage.get_by_placeholder("售底价(6位以内正整数)").fill("200")
        newPage.get_by_role("button", name="提交").click()
        newPage.get_by_role("dialog").get_by_role("button", name="提交").click()
        self.wait_for_alert(newPage, '申请成功')  # 等待流程页面提交成功

    @UIlogging
    def check_sucess_submit(self, newPage: Page) -> Locator:
        """
        校验流程是否提交成功
        :return:
        """
        newPage.get_by_text("出售上架").click()
        return newPage.locator(".el-message__content")

    @UIlogging
    def property_verify(self, newPage: Page, headers: dict, propertyEffectiveNo: str) -> Locator:
        """
        房源验真
        :param newPage:
        :return:
        """
        newPage.get_by_text("房源维护").click()
        newPage.get_by_text("申请验真").click()
        newPage.get_by_role("button", name="发送").first.click()
        newPage.get_by_placeholder("请输入").click()
        time.sleep(3)  # 等待验证码落库
        smsCode = self.api.sms_code(headers, propertyEffectiveNo)
        newPage.get_by_placeholder("请输入").fill(smsCode)
        newPage.get_by_role("button", name="提交").click()
        newPage.get_by_role("button", name="我知道了").click()
        return newPage.get_by_role("dialog")
