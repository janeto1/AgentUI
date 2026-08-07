# -*- coding: utf-8 -*-
# @Time : 2025/8/29
# @Author : ruanyf1
import re
from xml.etree.ElementPath import xpath_tokenizer

from playwright.async_api import Page
from playwright.sync_api import Locator
from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging

"""
客源列表
"""


class CustomerSearch(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def search_customer_byNo(self, customerNo: str):
        """
        根据客源编号查询客源信息
        :param customerNo:
        :return:
        """
        custManLoc = self.page.get_by_text("客源管理")
        custManLoc.wait_for(state="visible", timeout=2000)
        custManLoc.click()
        self.page.get_by_role("button", name="重置").click()
        self.page.wait_for_timeout(timeout=500)
        self.page.get_by_placeholder("请输入客源ID").click()
        self.page.get_by_placeholder("请输入客源ID").fill(customerNo)
        self.page.get_by_role("button", name="搜索").click()
        self.check_page(self.page)

    @UIlogging
    def check_customer_list(self, newPage: Page) -> int:
        """
        检查客源列表
        :return:
        """
        listCount = self.get_element_count(newPage, "//*[@id='customer-out-box']/ul/li")
        return listCount

    @UIlogging
    def search_customer_byPhone(self, newPage: Page, custPhone) -> None:
        """
        搜索待确认客户
        :param newPage:
        :param role:
        :return:
        """
        newPage.get_by_text("客源管理").click()
        newPage.get_by_placeholder("请输入手机号").click()
        newPage.get_by_placeholder("请输入手机号").fill(custPhone)
        newPage.get_by_role("button", name="标签 ").click()
        newPage.locator("//div[@class='tw-select']//div[text()='待确认']").click()
        newPage.get_by_role("button", name="搜索").click()

    @UIlogging
    def search_customer_byType(self, newPage: Page, role: str) -> Page:
        """
        租购类型筛选
        :param newPage:
        :param type: 求购 、求租:
        :return:
        """
        channel = {
            "agent": "//*[@id='customer-out-box']/ul//div[1]/b",
            "manager": "//div[@class='customer-list']//ul//div[1]/b"
        }
        xpath = channel.get(role, "")
        newPage.locator("//span[contains(text(),'租购类别')]").click()
        newPage.locator("(//div[@class='tw-select'])[last()]//div[text()='求购']").click()
        newPage.get_by_role("button", name="搜索").click()
        with newPage.expect_popup() as page_info:
            newPage.locator(xpath).first.click()
        auditPage = page_info.value
        self.check_page(auditPage)
        return auditPage

    @UIlogging
    def choice_first_customer(self, newPage: Page, role: str) -> Page:
        """
        选择第一个客源
        :param newPage:
        :param role: agent 、manager
        :return:
        """
        channel = {
            "agent": "//*[@id='customer-out-box']/ul//div[1]/b",
            "manager": "//div[@class='customer-list']//ul//div[1]/b"
        }
        xpath = channel.get(role, "")
        with newPage.expect_popup() as page_info:
            newPage.locator(xpath).first.click()
        auditPage = page_info.value
        self.check_page(auditPage)
        return auditPage

    @UIlogging
    def customer_search_follow(self, ) -> str:
        """
        客源列表跟进
        :return:
        """
        followLoc = self.page.locator("xpath=//button/span[text()='跟进']")
        followLoc.first.click()

        self.page.get_by_text("号码管理").click()
        self.page.get_by_role("button", name="关闭").click()

        self.page.get_by_text("真实号码").first.click()
        # 等待文本内容更新
        phoneLoc = self.page.locator("xpath=//dd/span[1]")
        self.page.wait_for_timeout(500)
        current_text = phoneLoc.first.text_content()
        phoneNum = current_text

        self.page.locator("label").filter(has_text="剖析客需").click()
        # callIconLoc = self.page.locator("xpath=//i[@class='tw-phone-icon ing']")
        # callIconLoc.first.click()

        self.page.wait_for_timeout(1000)
        self.page.get_by_role("button", name="Close").click()
        return phoneNum

    @UIlogging
    def customer_search_follow_with_attachment(self, newPage: Page, content: str, image_path: str) -> None:
        """
        客源列表-跟进（邀约带看+附件）
        :param newPage:
        :param content: 跟进内容（10~500字）
        :param image_path: 附件图片路径
        :return:
        """
        # 点击列表跟进按钮
        newPage.get_by_role("button", name="跟进", exact=True).click()

        try:
            # 填写跟进内容
            newPage.get_by_placeholder("请输入10~500").click()
            newPage.get_by_placeholder("请输入10~500").fill(content)
            # 选择邀约带看
            newPage.locator("label").filter(has_text="邀约带看").click()
            # 上传附件
            self.upload_file(newPage, image_path)
            # 提交
            newPage.wait_for_timeout(1500)
            newPage.get_by_role("button", name="提交").click()
            # 等待跟进数据回写（后端/ES 异步写入，避免立即进详情查不到）
            newPage.wait_for_timeout(500)
        finally:
            # 确保关闭所有弹框，避免异常中断
            self.close_popup(newPage, "Close")
