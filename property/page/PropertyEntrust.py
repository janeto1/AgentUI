# -*- coding: utf-8 -*-
# @Time : 2024/5/14 11:58
# @Author : ruanyf1
import re
from playwright.async_api import Page
from utils.TimeTool import time_after

from utils.LoggerDecorator import UIlogging

"""
二手房源委托
"""


class PropertyEntrust:
    def __init__(self, page: Page):
        self.page = page

    @UIlogging
    def select_common_entrust(self, newPage: Page) -> None:
        """
        房源维护选择申请挂牌委托
        :return:
        """
        newPage.get_by_text("房源维护").click()
        newPage.get_by_text("申请挂牌委托").click()

    @UIlogging
    def reset_common_entrust(self, newPage: Page) -> Page:
        """
        已经存在委托，并点击重新制作
        :return:
        """
        newPage.get_by_text("房源维护").click()
        newPage.get_by_text("申请挂牌委托").click()
        with newPage.expect_popup() as pageReset_info:
            newPage.get_by_role("button", name="前往查看").click()
        pageReset = pageReset_info.value
        pageReset.get_by_text("重新制作").click()
        pageReset.get_by_role("button", name="打印空白协议").click()
        return pageReset

    @UIlogging
    def choice_common_blank_entrust(self, newPage: Page) -> Page:
        """
         选择打印空白协议
        :return:
        """
        with newPage.expect_popup() as printPage:
            newPage.get_by_role("button", name="打印空白协议").click()
        return printPage.value

    @UIlogging
    def start_common_entrust_flow(self, newPage: Page) -> None:
        """
         选择打印空白协议
        :return:
        """
        newPage.get_by_role("button", name="打印协议").click()
        alert = newPage.wait_for_selector("role=alert", timeout=10000)
        if "打印成功" in alert.text_content():
            start_flow_button = newPage.get_by_role("button", name="发起流程")
            start_flow_button.click()
        else:
            raise Exception("挂牌委托流程打印失败'")

    @UIlogging
    def common_entrust_house(self, newPage: Page) -> None:
        """
        一般委托-房屋信息填写
        :param newPage:
        :return:
        """
        newPage.get_by_placeholder("请选择装修情况").click()
        newPage.locator("li").filter(has_text="毛坯").click()
        newPage.get_by_placeholder("请选择抵押情况").click()
        newPage.get_by_text("无").nth(4).click()
        newPage.get_by_placeholder("请选择租赁情况").click()
        newPage.locator("li").filter(has_text="无").nth(4).click()
        newPage.get_by_placeholder("请选择权利限制").click()
        newPage.locator("li").filter(has_text="否").nth(1).click()
        newPage.get_by_placeholder("请选择违章搭建").click()
        newPage.locator("li").filter(has_text="否").nth(1).click()
        newPage.get_by_placeholder("请选择户口情况").click()
        newPage.locator("li").filter(has_text="无").nth(4).click()

    @UIlogging
    def common_entrust_certificate(self, newPage: Page) -> None:
        """
        一般委托-产证信息填写
        :param newPage:
        :return:
        """
        newPage.get_by_placeholder("请输入产证编号").click()
        newPage.get_by_placeholder("请输入产证编号").fill("")
        newPage.get_by_placeholder("请输入产证编号").press("CapsLock")
        newPage.get_by_placeholder("请输入产证编号").fill("CESHI10000001")
        newPage.get_by_placeholder("请选择产权共有人").click()
        newPage.locator("li").filter(has_text="有").nth(4).click()
        newPage.get_by_placeholder("请输入所有产权人姓名").click()
        newPage.get_by_placeholder("请输入所有产权人姓名").press("CapsLock")
        newPage.get_by_placeholder("请输入所有产权人姓名").fill("测试")
        newPage.get_by_placeholder("请选择", exact=True).first.click()
        newPage.get_by_text("护照").nth(1).click()
        newPage.get_by_placeholder("请输入证件号码").first.click()
        newPage.get_by_placeholder("请输入证件号码").first.fill("HZ000001")
        newPage.get_by_placeholder("请选择", exact=True).nth(1).click()
        newPage.get_by_text("手机").nth(1).click()
        newPage.get_by_placeholder("位手机号码").first.click()
        newPage.get_by_placeholder("位手机号码").first.fill("18501899822")
        newPage.get_by_placeholder("请选择产调资料").click()
        newPage.locator("li").filter(has_text="无").nth(4).click()

    @UIlogging
    def common_entrust(self, newPage: Page) -> None:
        """
        一般委托-委托信息填写
        :param newPage:
        :return:
        """
        start, end = time_after(40)  # 委托40天
        newPage.get_by_placeholder("请输入", exact=True).click()
        newPage.get_by_placeholder("请输入", exact=True).fill("200")
        newPage.get_by_placeholder("开始日期").fill(start)
        newPage.get_by_placeholder("结束日期").fill(end)

    @UIlogging
    def common_entrust_upload(self, newPage: Page, filePath: str) -> None:
        """
        一般委托-附件上传
        :param newPage:
        :return:
        """
        timeout = 10000
        # 委托协议
        newPage.locator("//div[@id='upload1']//input[@type='file' and @name='file']").first.set_input_files(filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 产证
        newPage.locator("//div[@id='upload2']//input[@type='file' and @name='file']").first.set_input_files(filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 产权人身份证（正反面）
        newPage.locator("//div[@id='upload3']//input[@type='file' and @name='file']").first.set_input_files(filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        newPage.locator("//div[@id='upload3']//input[@type='file' and @name='file']").nth(1).set_input_files(filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 提交委托
        newPage.get_by_role("button", name="提交").click()
        # 等待提交成功
        alert = newPage.wait_for_selector("role=alert", timeout=timeout)
        if "申请成功" not in alert.text_content():
            raise Exception("挂牌委托流程发起失败'")
