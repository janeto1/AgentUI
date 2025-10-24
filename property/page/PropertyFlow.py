# -*- coding: utf-8 -*-
# @Time : 2025/8/21
# @Author : ruanyf1

import re
from playwright.sync_api import Page
from base.BasePage import BasePage
from flow.page.FlowCenter import FlowCenter
from utils.LoggerDecorator import UIlogging
from utils.TimeTool import time_after

"""
房源流程页面
"""


class PropertyFlow(FlowCenter):
    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def flow_submit_property_unshelf(self, newPage: Page, filePath: str) -> None:
        """
        提交房源下架流程
        :param newPage:
        :return:
        """
        timeout = 2000
        reasonLoc = newPage.locator(
            "xpath=//div/span[contains(text(),'申请原因')]/following-sibling::div//input[@placeholder='请选择']")
        reasonLoc.click()
        newPage.locator("li").filter(has_text="房东不卖了").click()
        newPage.locator("//input[@type='file']").first.set_input_files(filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        newPage.get_by_role("button", name="提交").click()
        self.wait_for_alert(newPage, "申请成功")

    @UIlogging
    def flow_common_blank_entrust(self, newPage: Page) -> Page:
        """
         选择打印空白协议
        :return:
        """
        with newPage.expect_popup() as printPage:
            newPage.get_by_role("button", name="打印空白协议").click()
        self.check_page(printPage.value)
        return printPage.value

    @UIlogging
    def flow_common_entrust_flow(self, newPage: Page, trade_type: str) -> None:
        """
         选择打印空白协议 (不区分挂牌和VIP)
        :return:
        """
        newPage.wait_for_timeout(1000)
        newPage.reload()
        newPage.wait_for_timeout(2000)
        if trade_type == "买卖":  # 买卖房源才有保证金提示
            self.close_popup(newPage, "我已知晓")
        newPage.get_by_role("button", name="打印协议").click()
        alert = newPage.wait_for_selector("role=alert", timeout=10000)
        if "打印成功" in alert.text_content():
            start_flow_button = newPage.get_by_role("button", name="发起流程")
            start_flow_button.click()
        else:
            raise Exception("委托流程打印失败'")

    @UIlogging
    def flow_common_entrust_house(self, newPage: Page) -> None:
        """
        一般委托-房屋信息填写
        :param newPage:
        :return:
        """
        newPage.get_by_placeholder("请选择装修情况").click()
        newPage.locator("li").filter(has_text="毛坯").click()
        newPage.get_by_placeholder("请选择抵押情况").click()
        newPage.locator("text=无").last.click()
        newPage.get_by_placeholder("请选择租赁情况").click()
        newPage.locator("text=无").last.click()
        newPage.get_by_placeholder("请选择权利限制").click()
        newPage.locator("li").filter(has_text="否").nth(1).click()
        newPage.get_by_placeholder("请选择违章搭建").click()
        newPage.locator("li").filter(has_text="否").nth(1).click()
        newPage.get_by_placeholder("请选择户口情况").click()
        newPage.locator("text=无").last.click()

    @UIlogging
    def flow_vip_entrust_house(self, newPage: Page) -> None:
        """
        VIP委托-房屋信息填写
        :param newPage:
        :return:
        """
        start, end = time_after(180)  # 租赁180天
        newPage.get_by_placeholder("请输入车位地址").click()
        newPage.get_by_placeholder("请输入车位地址").fill("车位地址测试")
        newPage.get_by_placeholder("请选择房屋年限").click()
        newPage.get_by_text("满五", exact=True).click()
        newPage.get_by_placeholder("请选择唯一住房").click()
        newPage.locator("li").filter(has_text="是").nth(2).click()
        newPage.get_by_placeholder("请选择装修情况").click()
        newPage.locator("li").filter(has_text="毛坯").click()
        newPage.get_by_placeholder("请选择抵押情况").click()
        newPage.locator("text=有").last.click()
        # newPage.locator("li").filter(has_text="有").nth(4).click()
        newPage.get_by_placeholder("请选择抵押权人").click()
        newPage.locator("li").filter(has_text="银行").click()
        newPage.get_by_placeholder("请输入抵押金额").click()
        newPage.get_by_placeholder("请输入抵押金额").fill("10")
        newPage.get_by_placeholder("请选择租赁情况").click()
        newPage.locator("text=有").last.click()
        # newPage.locator("li").filter(has_text="有").nth(4).click()
        newPage.get_by_placeholder("请输入房屋租金").click()
        newPage.get_by_placeholder("请输入房屋租金").fill("3500")
        newPage.get_by_placeholder("开始日期").first.click()
        newPage.get_by_placeholder("开始日期").first.fill(start)
        newPage.get_by_placeholder("结束日期").first.click()
        newPage.get_by_placeholder("结束日期").first.fill(end)
        newPage.get_by_placeholder("请选择优先购买权").click()
        newPage.locator("li").filter(has_text="不放弃").click()
        newPage.get_by_placeholder("请选择权利限制").click()
        newPage.locator("li").filter(has_text="否").nth(3).click()
        newPage.get_by_placeholder("请选择违章搭建").click()
        newPage.locator("li").filter(has_text="是").nth(2).click()
        newPage.get_by_placeholder("请选择户口情况").click()
        newPage.locator("text=有").last.click()
        # newPage.locator("li").filter(has_text="有").nth(4).click()
        newPage.get_by_placeholder("请选择户口迁出").click()
        newPage.locator("li").filter(has_text="否").nth(4).click()

    @UIlogging
    def flow_rent_vip_entrust_house(self, newPage: Page) -> None:
        """
        VIP委托-房屋信息填写
        :param newPage:
        :return:
        """
        newPage.get_by_placeholder("请选择装修情况").click()
        newPage.locator("li").filter(has_text="毛坯").click()

    @UIlogging
    def flow_common_entrust_certificate(self, newPage: Page, trade_type: str, certificate: dict) -> None:
        """
        一般委托-产证信息填写 (不区分挂牌和VIP)
        :param newPage:
        :return:
        """
        if trade_type == "买卖":
            newPage.locator("div").filter(
                has_text=re.compile(r"^2000年至2016年10月2016.*“按产调填写”$")).get_by_placeholder("请选择").click()
            newPage.get_by_text("年10月至今").click()
            newPage.get_by_placeholder("年份").click()
            newPage.get_by_placeholder("年份").fill("2017")
            newPage.get_by_placeholder("区简").click()
            newPage.get_by_placeholder("区简").fill("浦")
            newPage.get_by_placeholder("位编号").click()
            newPage.get_by_placeholder("位编号").fill("123456")
        else:
            newPage.get_by_placeholder("请输入产证编号").click()
            newPage.get_by_placeholder("请输入产证编号").fill("CZBHA0001")
        newPage.get_by_placeholder("请选择产权共有人").click()
        newPage.locator("text=有").last.click()
        # newPage.locator("li").filter(has_text="有").nth(4).click()
        ownerLoc = newPage.locator("xpath=//input[@placeholder='请输入产权人' or @placeholder='请输入所有产权人姓名']")
        ownerLoc.click()
        ownerLoc.fill(certificate["certificateName"])
        newPage.locator(
            "xpath=//label[@for='birthCertificate.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']").first.click()
        newPage.get_by_text("身份证").nth(3).click()
        newPage.get_by_placeholder("请输入证件号码").first.click()
        newPage.get_by_placeholder("请输入证件号码").first.fill(certificate["certificateNo"])
        newPage.locator(
            "xpath=//label[@for='birthCertificate.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']").click()
        newPage.get_by_text("手机").nth(1).click()
        newPage.get_by_placeholder("位手机号码").first.click()
        newPage.get_by_placeholder("位手机号码").first.fill(certificate["certificatePhone"])
        newPage.get_by_placeholder("请选择产调资料").click()
        newPage.locator("text=有").last.click()
        # newPage.locator("li").filter(has_text="有").nth(4).click()

    @UIlogging
    def flow_rent_vip_entrust_certificate(self, newPage: Page, certificate: dict) -> None:
        """
        租赁VIP产权信息
        :param newPage:
        :return:
        """
        newPage.locator("div").filter(
            has_text=re.compile(r"^2000年至2016年10月2016.*“按产调填写”$")).get_by_placeholder("请选择").click()
        newPage.get_by_text("年10月至今").click()
        newPage.get_by_placeholder("年份").click()
        newPage.get_by_placeholder("年份").fill("2017")
        newPage.get_by_placeholder("区简").click()
        newPage.get_by_placeholder("区简").fill("浦")
        newPage.get_by_placeholder("位编号").click()
        newPage.get_by_placeholder("位编号").fill("123456")

        newPage.get_by_placeholder("请选择产权共有人").click()
        newPage.locator("li").filter(has_text="有").click()
        ownerLoc = newPage.locator("xpath=//input[@placeholder='请输入产权人' or @placeholder='请输入所有产权人姓名']")
        ownerLoc.click()
        ownerLoc.fill(certificate["certificateName"])
        newPage.locator(
            "xpath=//label[@for='birthCertificate.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']").first.click()
        newPage.get_by_text("身份证").nth(3).click()
        newPage.get_by_placeholder("请输入证件号码").first.click()
        newPage.get_by_placeholder("请输入证件号码").first.fill(certificate["certificateNo"])
        newPage.locator(
            "xpath=//label[@for='birthCertificate.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']").click()
        newPage.get_by_text("手机").nth(1).click()
        newPage.get_by_placeholder("位手机号码").first.click()
        newPage.get_by_placeholder("位手机号码").first.fill(certificate["certificatePhone"])

    @UIlogging
    def flow_vip_entrust_certificate(self, newPage: Page, trade_type: str, certificate: dict) -> None:
        """
         VIP-产证信息填写
        :param newPage:
        :return:
        """
        if trade_type == "买卖":
            newPage.locator("div").filter(
                has_text=re.compile(r"^2000年至2016年10月2016.*“按产调填写”$")).get_by_placeholder("请选择").click()
            newPage.get_by_text("年10月至今").click()
            newPage.get_by_placeholder("年份").click()
            newPage.get_by_placeholder("年份").fill("2017")
            newPage.get_by_placeholder("区简").click()
            newPage.get_by_placeholder("区简").fill("浦")
            newPage.get_by_placeholder("位编号").click()
            newPage.get_by_placeholder("位编号").fill("123456")
        else:
            newPage.get_by_placeholder("请输入产证编号").click()
            newPage.get_by_placeholder("请输入产证编号").fill("CZBHA0001")
        newPage.get_by_placeholder("请选择产权共有人").click()
        newPage.locator("text=有").last.click()
        # newPage.locator("li").filter(has_text="有").nth(4).click()
        ownerLoc = newPage.locator("xpath=//input[@placeholder='请输入产权人' or @placeholder='请输入所有产权人姓名']")
        ownerLoc.click()
        ownerLoc.fill(certificate["certificateName"])
        newPage.locator(
            "xpath=//label[@for='birthCertificate.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']").first.click()
        newPage.get_by_text("身份证", exact=True).nth(1).click()
        newPage.get_by_placeholder("请输入证件号码").first.click()
        newPage.get_by_placeholder("请输入证件号码").first.fill(certificate["certificateNo"])
        newPage.locator(
            "xpath=//label[@for='birthCertificate.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']").click()
        newPage.get_by_text("手机").nth(1).click()
        newPage.get_by_placeholder("位手机号码").first.click()
        newPage.get_by_placeholder("位手机号码").first.fill(certificate["certificatePhone"])
        newPage.get_by_placeholder("请选择产调资料").click()
        newPage.locator("text=有").last.click()
        # newPage.locator("li").filter(has_text="有").nth(4).click()

    @UIlogging
    def flow_common_info_entrust(self, newPage: Page, entrust: str) -> None:
        """
        一般委托-委托信息填写
        :param newPage:
        :return:
        """
        start, end = time_after(40)  # 委托40天
        newPage.get_by_placeholder("请输入委托人姓名").click()
        newPage.get_by_placeholder("请输入委托人姓名").fill(entrust["entrustName"])
        ownerPhoneNumTp = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']")
        ownerPhoneNumTp.click()
        newPage.get_by_text("手机").nth(1).click()
        ownerPhoneNumVl = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='11位手机号码']")
        ownerPhoneNumVl.click()
        ownerPhoneNumVl.fill(entrust["entrustPhone"])
        ownerIdNoTp = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']")
        ownerIdNoTp.click()
        newPage.get_by_text("身份证").nth(3).click()
        ownerIdNoVl = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请输入证件号码']")
        ownerIdNoVl.click()
        ownerIdNoVl.fill(entrust["entrustNo"])
        newPage.get_by_placeholder("请输入", exact=True).click()
        newPage.get_by_placeholder("请输入", exact=True).fill(entrust["entrustPrice"])
        newPage.get_by_placeholder("开始日期").click()
        newPage.get_by_placeholder("开始日期").fill(start)
        newPage.get_by_placeholder("结束日期").click()
        newPage.get_by_placeholder("结束日期").fill(end)

    @UIlogging
    def flow_vip_entrust(self, newPage: Page, entrust: dict) -> None:
        """
        VIP-委托信息填写(买卖公用)
        :param newPage:
        :return:
        """
        start, end = time_after(40)  # 委托40天
        newPage.get_by_placeholder("请输入委托人姓名").click()
        newPage.get_by_placeholder("请输入委托人姓名").fill(entrust["entrustName"])
        ownerPhoneNumTpLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']")
        ownerPhoneNumTpLoc.click()
        newPage.get_by_text("手机").nth(1).click()
        ownerPhoneNumVlLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='11位手机号码']")
        ownerPhoneNumVlLoc.click()
        ownerPhoneNumVlLoc.fill(entrust["entrustPhone"])
        ownerIdNoTpLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']")
        ownerIdNoTpLoc.click()
        newPage.get_by_text("身份证", exact=True).nth(1).click()
        ownerIdNoVlLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请输入证件号码']")
        ownerIdNoVlLoc.click()
        ownerIdNoVlLoc.fill(entrust["entrustNo"])
        newPage.get_by_placeholder("请输入", exact=True).first.click()
        newPage.get_by_placeholder("请输入", exact=True).first.fill(entrust["entrustPrice"])
        startDateloc = newPage.get_by_placeholder("开始日期").nth(1)
        startDateloc.click()
        startDateloc.fill(start)
        endDataloc = newPage.get_by_placeholder("结束日期").nth(1)
        endDataloc.click()
        endDataloc.fill(end)
        newPage.locator(
            "//label[@for='entrust.netPrice']/following-sibling::div//input[@placeholder='请选择']").click()
        # newPage.locator("li").filter(has_text="是").nth(3).click()
        newPage.locator("text=是").last.click()

    @UIlogging
    def flow_rent_vip_entrust(self, newPage: Page, entrust: dict) -> None:
        """
        VIP-委托信息填写(租赁)
        :param newPage:
        :return:
        """
        start, end = time_after(40)  # 委托40天
        newPage.get_by_placeholder("请输入委托人姓名").click()
        newPage.get_by_placeholder("请输入委托人姓名").fill(entrust["entrustName"])
        ownerPhoneNumTpLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']")
        ownerPhoneNumTpLoc.click()
        newPage.get_by_text("手机").nth(1).click()
        ownerPhoneNumVlLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='11位手机号码']")
        ownerPhoneNumVlLoc.click()
        ownerPhoneNumVlLoc.fill(entrust["entrustPhone"])
        ownerIdNoTpLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']")
        ownerIdNoTpLoc.click()
        newPage.get_by_text("身份证", exact=True).nth(1).click()
        ownerIdNoVlLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请输入证件号码']")
        ownerIdNoVlLoc.click()
        ownerIdNoVlLoc.fill(entrust["entrustNo"])
        newPage.get_by_placeholder("请输入", exact=True).first.click()
        newPage.get_by_placeholder("请输入", exact=True).first.fill(entrust["entrustPrice"])
        startDateloc = newPage.get_by_placeholder("开始日期")
        startDateloc.click()
        startDateloc.fill(start)
        endDataloc = newPage.get_by_placeholder("结束日期")
        endDataloc.click()
        endDataloc.fill(end)

    @UIlogging
    def flow_vip_sign(self, newPage: Page) -> None:
        """
        VIP-签约要素
        :param newPage:
        :return:
        """
        newPage.locator(
            "//label[@for='contractElements.firstNodeCode']/following-sibling::div//input[@placeholder='请选择']").click()
        newPage.locator("li").filter(has_text="网签").nth(1).click()
        newPage.locator(
            "//label[@for='contractElements.secondNodeCode']/following-sibling::div//input[@placeholder='请选择']").click()
        newPage.locator("li").filter(has_text="过户").nth(2).click()
        newPage.locator(
            "//label[@for='contractElements.lastNodeCode']/following-sibling::div//input[@placeholder='请选择']").click()
        newPage.locator("li").filter(has_text="结案").click()

    @UIlogging
    def flow_common_entrust_upload(self, newPage: Page, filePath: str) -> None:
        """
        一般委托-附件上传
        :param newPage:
        :return:
        """
        timeout = 10000
        # 委托协议
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload1']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 产证
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload2']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 产权人身份证（正反面）
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload3']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload3']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 提交委托
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def flow_vip_entrust_upload(self, newPage: Page, filePath: str) -> None:
        """
        VIP-附件上传
        :param newPage:
        :return:
        """

        timeout = 10000
        # 委托协议
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload1']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 产证
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload2']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 产调
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload3']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 产权人身份证（正反面）
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload4']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload4']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 银行卡（正反面）
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload6']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload6']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # 提交委托
        newPage.get_by_role("button", name="提交").click()
        # 等待提交成功
        self.wait_for_alert(newPage, "申请成功")
