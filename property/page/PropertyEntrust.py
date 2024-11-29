# -*- coding: utf-8 -*-
# @Time : 2024/5/14 11:58
# @Author : ruanyf1
import re
from playwright.async_api import Page
from base.BasePage import BasePage
from utils.TimeTool import time_after
from utils.LoggerDecorator import UIlogging

"""
二手房源委托
"""


class PropertyEntrust(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def select_common_entrust(self, newPage: Page, entrustType: str) -> None:
        """
        房源维护选择申请挂牌委托 (不区分挂牌和VIP)
        :return:
        """
        # newPage.pause()
        newPage.get_by_text("房源维护").click()
        newPage.get_by_text(entrustType).click()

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
         选择打印空白协议 (不区分挂牌和VIP)
        :return:
        """
        newPage.reload()
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("button", name="我已知晓").click()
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
    def vip_entrust_house(self, newPage: Page) -> None:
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
        newPage.locator("li").filter(has_text="有").nth(4).click()
        newPage.get_by_placeholder("请选择抵押权人").click()
        newPage.locator("li").filter(has_text="银行").click()
        newPage.get_by_placeholder("请输入抵押金额").click()
        newPage.get_by_placeholder("请输入抵押金额").fill("10")
        newPage.get_by_placeholder("请选择租赁情况").click()
        newPage.locator("li").filter(has_text="有").nth(4).click()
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
        newPage.locator("li").filter(has_text="有").nth(4).click()
        newPage.get_by_placeholder("请选择户口迁出").click()
        newPage.locator("li").filter(has_text="否").nth(4).click()

    @UIlogging
    def common_entrust_certificate(self, newPage: Page, certificate: dict) -> None:
        """
        一般委托-产证信息填写 (不区分挂牌和VIP)
        :param newPage:
        :return:
        """
        newPage.locator("div").filter(
            has_text=re.compile(r"^2000年至2016年10月2016.*“按产调填写”$")).get_by_placeholder("请选择").click()
        newPage.get_by_text("年10月至今").click()
        newPage.get_by_placeholder("年份").click()
        newPage.get_by_placeholder("年份").fill(certificate['certificateYear'])
        newPage.get_by_placeholder("区简").click()
        newPage.get_by_placeholder("区简").fill(certificate['certificateArea'])
        newPage.get_by_placeholder("位编号").click()
        newPage.get_by_placeholder("位编号").fill(certificate['certificateCode'])
        newPage.get_by_placeholder("请选择产权共有人").click()
        newPage.locator("li").filter(has_text="有").nth(4).click()
        newPage.get_by_placeholder("请输入所有产权人姓名").click()
        newPage.get_by_placeholder("请输入所有产权人姓名").fill(certificate['certificateName'])
        newPage.locator(
            "xpath=//label[@for='birthCertificate.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']").first.click()
        newPage.get_by_text("身份证").nth(3).click()
        newPage.get_by_placeholder("请输入证件号码").first.click()
        newPage.get_by_placeholder("请输入证件号码").first.fill(certificate['certificateNo'])
        newPage.locator(
            "xpath=//label[@for='birthCertificate.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']").click()
        newPage.get_by_text("手机").nth(1).click()
        newPage.get_by_placeholder("位手机号码").first.click()
        newPage.get_by_placeholder("位手机号码").first.fill(certificate['certificatePhone'])
        newPage.get_by_placeholder("请选择产调资料").click()
        newPage.locator("li").filter(has_text="有").nth(4).click()

    @UIlogging
    def common_entrust(self, newPage: Page) -> None:
        """
        一般委托-委托信息填写
        :param newPage:
        :return:
        """
        start, end = time_after(40)  # 委托40天
        newPage.get_by_placeholder("请输入委托人姓名").click()
        newPage.get_by_placeholder("请输入委托人姓名").fill("方圆")
        ownerPhoneNumTp = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']")
        ownerPhoneNumTp.click()
        newPage.get_by_text("手机").nth(1).click()
        ownerPhoneNumVl = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='11位手机号码']")
        ownerPhoneNumVl.click()
        ownerPhoneNumVl.fill("18789098921")
        ownerIdNoTp = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']")
        ownerIdNoTp.click()
        newPage.get_by_text("身份证").nth(3).click()
        ownerIdNoVl = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请输入证件号码']")
        ownerIdNoVl.click()
        ownerIdNoVl.fill("420581200003130637")
        newPage.get_by_placeholder("请输入", exact=True).click()
        newPage.get_by_placeholder("请输入", exact=True).fill("230")
        newPage.get_by_placeholder("开始日期").click()
        newPage.get_by_placeholder("开始日期").fill(start)
        newPage.get_by_placeholder("结束日期").click()
        newPage.get_by_placeholder("结束日期").fill(end)

    @UIlogging
    def vip_entrust(self, newPage: Page) -> None:
        """
        VIP-委托信息填写
        :param newPage:
        :return:
        """

        start, end = time_after(40)  # 委托40天
        newPage.get_by_placeholder("请输入委托人姓名").click()
        newPage.get_by_placeholder("请输入委托人姓名").fill("李志忠")
        ownerPhoneNumTpLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']")
        ownerPhoneNumTpLoc.click()
        newPage.get_by_text("手机").nth(1).click()
        ownerPhoneNumVlLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='11位手机号码']")
        ownerPhoneNumVlLoc.click()
        ownerPhoneNumVlLoc.fill("15026554421")
        ownerIdNoTpLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']")
        ownerIdNoTpLoc.click()
        newPage.get_by_text("身份证").nth(3).click()
        ownerIdNoVlLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请输入证件号码']")
        ownerIdNoVlLoc.click()
        ownerIdNoVlLoc.fill("420528195209039112")
        newPage.get_by_placeholder("请输入", exact=True).first.click()
        newPage.get_by_placeholder("请输入", exact=True).first.fill("560")
        startDateloc = newPage.get_by_placeholder("开始日期").nth(1)
        startDateloc.click()
        startDateloc.fill(start)
        endDataloc = newPage.get_by_placeholder("结束日期").nth(1)
        endDataloc.click()
        endDataloc.fill(end)
        newPage.locator(
            "//label[@for='entrust.netPrice']/following-sibling::div//input[@placeholder='请选择']").click()
        newPage.locator("li").filter(has_text="是").nth(3).click()

    @UIlogging
    def vip_sign(self, newPage: Page) -> None:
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
    def common_entrust_upload(self, newPage: Page, filePath: str) -> None:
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
    def vip_entrust_upload(self, newPage: Page, filePath: str) -> None:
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
        alert = newPage.wait_for_selector("role=alert", timeout=timeout)
        if "申请成功" not in alert.text_content():
            raise Exception("挂牌委托流程发起失败'")
