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
    def api_scan_detail(self, headers: dict, roomNo: str) -> dict:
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
        newPage.wait_for_timeout(timeout=2000)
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
    def property_verify(self, newPage: Page, headers: dict, propertyEffectiveNo: str) -> None:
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
        # return newPage.get_by_role("dialog")

    @UIlogging
    def edit_publish_message(self, newPage: Page) -> None:
        """
        编辑房源发布信息
        :param newPage:
        :return:
        """
        newPage.wait_for_timeout(timeout=1000)
        newPage.get_by_role("tab", name="发布信息").click()
        newPage.get_by_text("编辑发布").click()
        priceLoc = newPage.locator("div").filter(has_text=re.compile(r"^内网挂牌价：.*万元$")).get_by_role("textbox")
        priceLoc.click()
        priceLoc.fill("230")
        newPage.locator("div").filter(has_text=re.compile(r"^发布标题：.* 使用范文$")).locator("span").nth(
            3).click()
        newPage.locator("div").filter(has_text=re.compile(r"^小区介绍：使用范文$")).locator("span").click()
        newPage.locator("div").filter(has_text=re.compile(r"^税费解析：使用范文$")).locator("span").click()
        newPage.locator("div").filter(has_text=re.compile(r"^周边配套：使用范文$")).locator("span").click()
        newPage.locator("div").filter(has_text=re.compile(r"^交通出行：使用范文$")).locator("span").click()
        newPage.locator("div").filter(has_text=re.compile(r"^业主心态：使用范文$")).locator("span").click()
        newPage.get_by_role("button", name="保存提交").click()

    @UIlogging
    def start_picture_flow(self, newPage: Page) -> None:
        """
        实勘管理-发起实勘流程
        :param newPage:
        :return:
        """
        newPage.get_by_text("房源维护").click()
        newPage.locator("div").filter(has_text=re.compile(r"^实勘管理$")).click()
        picPage = self.open_new_page(menu='预约实勘', newPage=newPage)
        picPage.get_by_role("button", name="选择时间及摄影师").click()
        picPage.locator("xpath=//span[text()='可选']").first.click()
        picPage.get_by_label("预约拍摄").get_by_role("button", name="提交").click()
        picPage.get_by_role("radio", name="是").first.click()
        picPage.get_by_role("radio", name="已租").click()
        picPage.get_by_role("radio", name="有").click()
        picPage.get_by_role("radio", name="是").nth(1).click()
        picPage.get_by_role("textbox").click()
        picPage.get_by_role("textbox").fill("")
        picPage.get_by_role("textbox").press("CapsLock")
        picPage.get_by_role("textbox").fill("自动化测试")
        picPage.locator(".el-checkbox__inner").click()
        picPage.get_by_role("button", name="提交").click()

    @UIlogging
    def publish_by_sale(self, newPage: Page) -> None:
        """
        发布二手房源
        :param newPage:
        :return:
        """
        newPage.get_by_role("tab", name="发布信息").click()
        newPage.get_by_text("发布", exact=True).first.click()
        self.wait_for_alert(newPage, '操作成功')

    @UIlogging
    def logout_agent(self, ) -> None:
        """
        当前页面句柄退出经纪人空间
        :return:
        """
        self.page.locator("xpath=//span[@class='agent-header-username va-middle']").click()
        self.page.get_by_text("安全退出").click()
        self.page.get_by_role("button", name="确定").click()
