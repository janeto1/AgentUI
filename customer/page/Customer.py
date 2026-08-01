# -*- coding: utf-8 -*-
# @Time : 2025/8/28
# @Author : ruanyf1
import re

from playwright.async_api import Page
from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class Customer(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def edit_rent_customer_info(self, newPage: Page, custName: str, custPhone: str) -> bool:
        """
        录入租赁客户信息
        :param newPage:
        :param custoInfo:
        :return:
        """
        custManLoc = newPage.get_by_text("客源管理")
        custManLoc.wait_for(state="visible", timeout=2000)
        custManLoc.click()

        inputCustLoc = newPage.get_by_role("menuitem", name="录入客户")
        self.page.wait_for_timeout(1000)
        inputCustLoc.wait_for(state="visible", timeout=2000)
        inputCustLoc.click()

        newPage.get_by_role("radio", name="求租").click()

        firstClickLoc = newPage.locator(".el-input__inner").first
        firstClickLoc.wait_for(state="visible", timeout=2000)
        firstClickLoc.click()
        newPage.locator("li").filter(has_text="S").click()

        newPage.get_by_placeholder("位手机号码").dblclick()
        newPage.get_by_placeholder("位手机号码").fill(custPhone)

        nameLoc = newPage.locator(
            "xpath=//label[@for='customerName']/following-sibling::div//input[@placeholder='请输入']")
        nameLoc.click()
        nameLoc.fill(custName)
        newPage.locator(".el-cascader > .el-input > .el-input__inner").first.click()
        newPage.get_by_text("线下").click()
        newPage.get_by_text("驻守").click()
        newPage.locator(
            "div:nth-child(4) > div > .el-form-item > .el-form-item__content > .el-select > .el-input > .el-input__inner").first.click()
        newPage.locator("li").filter(has_text="整租").click()
        housingTypeLoc = newPage.locator(
            "div:nth-child(2) > .el-form-item > .el-form-item__content > .el-cascader > .el-input > .el-input__inner")
        housingTypeLoc.click()
        newPage.get_by_role("menuitem", name="普通住宅").click()
        newPage.get_by_role("menuitem", name="普通住宅").nth(1).click()
        newPage.locator("div").filter(has_text=re.compile(r"^室$")).get_by_placeholder("请输入").click()
        newPage.locator("div").filter(has_text=re.compile(r"^室$")).get_by_placeholder("请输入").fill("2")
        newPage.locator("div").filter(has_text=re.compile(r"^厅$")).get_by_placeholder("请输入").click()
        newPage.locator("div").filter(has_text=re.compile(r"^厅$")).get_by_placeholder("请输入").fill("1")
        newPage.locator(".w-105 > .el-input__inner").first.click()
        newPage.locator(".w-105 > .el-input__inner").first.fill("3500")
        newPage.locator("div:nth-child(3) > .el-input__inner").first.click()
        newPage.locator("div").filter(has_text=re.compile(r"^元-元$")).get_by_placeholder("请输入").nth(1).fill("5000")
        newPage.locator(".flex-justify-flex-start > .el-cascader > .el-input > .el-input__inner").first.click()
        newPage.get_by_text("浦东").click()
        newPage.get_by_text("北蔡").click()
        newPage.get_by_role("button", name="提交").click()
        newPage.wait_for_timeout(1000)
        return self.check_for_error_alerts(newPage)

    @UIlogging
    def edit_customer_info(self, newPage: Page, custName: str, custPhone: str) -> bool:
        """
        录入客户信息
        :param newPage:
        :param custoInfo:
        :return:
        """
        custManLoc = newPage.get_by_text("客源管理")
        custManLoc.wait_for(state="visible", timeout=2000)
        custManLoc.click()

        inputCustLoc = newPage.get_by_role("menuitem", name="录入客户")
        self.page.wait_for_timeout(1000)
        inputCustLoc.wait_for(state="visible", timeout=2000)
        inputCustLoc.click()

        first_input = newPage.locator(".el-input__inner").first
        first_input.wait_for(state="visible", timeout=2000)
        self.page.wait_for_timeout(1000)
        first_input.click()
        newPage.locator("li").filter(has_text="S").click()

        newPage.get_by_placeholder("位手机号码").click()
        newPage.get_by_placeholder("位手机号码").fill(custPhone)

        nameLoc = newPage.locator(
            "xpath=//label[@for='customerName']/following-sibling::div//input[@placeholder='请输入']")
        nameLoc.click()
        nameLoc.fill(custName)

        newPage.locator(".el-cascader > .el-input > .el-input__inner").first.click()
        newPage.get_by_text("线下").click()
        newPage.get_by_text("驻守").click()
        housingTypeLoc = newPage.locator(
            "div:nth-child(4) > div > .el-form-item > .el-form-item__content > .el-cascader > .el-input > .el-input__inner")
        housingTypeLoc.click()
        newPage.get_by_role("menuitem", name="普通住宅").click()
        newPage.get_by_role("menuitem", name="普通住宅").nth(1).click()
        newPage.locator(
            "div:nth-child(2) > .el-form-item > .el-form-item__content > .el-select > .el-input > .el-input__inner").first.click()
        newPage.get_by_text("刚需 - 婚房").click()
        newPage.locator(".w-105 > .el-input__inner").first.click()
        newPage.locator(".w-105 > .el-input__inner").first.fill("500")
        newPage.locator("div:nth-child(3) > .el-input__inner").first.click()
        newPage.locator("div").filter(has_text=re.compile(r"^万元-万元$")).get_by_placeholder("请输入").nth(1).fill(
            "500")
        newPage.locator("div").filter(has_text=re.compile(r"^室$")).get_by_placeholder("请输入").click()
        newPage.locator("div").filter(has_text=re.compile(r"^室$")).get_by_placeholder("请输入").fill("2")
        newPage.locator("div").filter(has_text=re.compile(r"^厅$")).get_by_placeholder("请输入").click()
        newPage.locator("div").filter(has_text=re.compile(r"^厅$")).get_by_placeholder("请输入").fill("1")
        newPage.locator(".flex-justify-flex-start > .el-cascader > .el-input > .el-input__inner").first.click()
        newPage.get_by_text("浦东").click()
        newPage.get_by_text("北蔡").click()
        newPage.get_by_role("button", name="提交").click()
        newPage.wait_for_timeout(1000)
        return self.check_for_error_alerts(newPage)

    @UIlogging
    def audit_customer(self, newPage: Page) -> str:
        """
        店长审核百分百
        :param newPage:
        :param role:
        :return:
        """
        newPage.get_by_text("百分百").click()
        newPage.wait_for_timeout(1000)
        # newPage.get_by_role("button", name="%回访").click()
        # self.close_popup(newPage, "Close")
        # newPage.locator("div").filter(has_text=re.compile(r"^即将呼叫.*$")).first.click()
        newPage.get_by_placeholder("请输入10~500").fill("店长可以百分百审核通过")
        newPage.get_by_role("radio", name="有效").click()
        newPage.get_by_role("button", name="确认").click()
        customerNoLoc = newPage.locator("xpath=//div/span/span[contains(text(),'客源编号：')]/following-sibling::span")
        customerNo = customerNoLoc.text_content().strip()
        return customerNo
