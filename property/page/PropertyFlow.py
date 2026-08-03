# -*- coding: utf-8 -*-
# @Time : 2025/8/21
# @Author : ruanyf1

import re
from playwright.sync_api import Page
from flow.page.FlowCenter import FlowCenter
from setting import ENTRUST_PHONE
from utils.LoggerDecorator import UIlogging
from utils.TimeTool import time_after, now_str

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
        # timeout = 2000
        # reasonLoc = newPage.locator(
        #     "xpath=//div/span[contains(text(),'申请原因')]/following-sibling::div//input[@placeholder='请选择']")
        # reasonLoc.click()
        # newPage.locator("li").filter(has_text="房东不卖了").click()
        # newPage.locator("//input[@type='file']").first.set_input_files(filePath)
        # newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
        # newPage.get_by_role("button", name="提交").click()

        # 下架优化+销假核销 20260203
        newPage.locator("div").filter(has_text=re.compile(r"^申请原因：不售已售其他$")).get_by_placeholder(
            "请选择").click()
        newPage.locator("li").filter(has_text="已售").click()
        newPage.get_by_placeholder("成交公司").click()
        newPage.locator("li").filter(has_text="上海链家房地产").click()
        newPage.get_by_placeholder("成交价格").click()
        newPage.get_by_placeholder("成交价格").fill("500")
        newPage.get_by_placeholder("成交日期").click()
        newPage.get_by_placeholder("成交日期").fill(now_str("%Y-%m-%d"))
        newPage.keyboard.press("Enter")
        newPage.locator("//input[@type='file']").first.set_input_files(filePath)
        newPage.wait_for_timeout(timeout=500)
        newPage.get_by_placeholder("请输入", exact=True).click()
        newPage.get_by_placeholder("请输入", exact=True).fill("下架审核通过")
        newPage.get_by_role("button", name="提交").click()
        self.wait_for_alert(newPage, "申请成功")

    @UIlogging
    def flow_common_blank_entrust(self, newPage: Page) -> Page:
        """
         选择打印空白协议
        :return:
        """
        newPage.wait_for_load_state("load")
        newPage.wait_for_timeout(timeout=1500)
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
        newPage.reload()
        newPage.wait_for_timeout(2000)
        self.close_popup(newPage, "我已知晓")
        newPage.get_by_role("button", name="打印协议").click()
        alert = newPage.wait_for_selector("role=alert", timeout=10000)
        if "打印成功" in alert.text_content():
            start_flow_button = newPage.get_by_role("button", name="发起流程")
            start_flow_button.click()
        else:
            raise Exception("委托流程打印失败'")

    @UIlogging
    def flow_common_entrust_flow_unit(self, newPage: Page, trade_type: str) -> None:
        """
         选择打印空白协议 (不区分挂牌和VIP)
        :return:
        """
        newPage.pause()
        newPage.reload()
        newPage.wait_for_timeout(2000)
        self.close_popup(newPage, "我已知晓")
        start_flow_button = newPage.get_by_role("button", name="发起流程")
        start_flow_button.click()

        # newPage.get_by_role("button", name="打印协议").click()
        # alert = newPage.wait_for_selector("role=alert", timeout=10000)
        # if "打印成功" in alert.text_content():
        #     start_flow_button = newPage.get_by_role("button", name="发起流程")
        #     start_flow_button.click()
        # else:
        #     raise Exception("委托流程打印失败'")

    @UIlogging
    def flow_common_entrust_house(self, newPage: Page, trade_type: str) -> None:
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
        # 新增 - 只有买卖有这个场景
        if trade_type == "买卖":
            newPage.locator(
                "xpath=//label[contains(text(),'产权车位：')]/following-sibling::div/div[1]//input[@placeholder='请选择']").click()
            newPage.locator("xpath=(//div[@class='el-scrollbar'])[last()]/div//span[text()='有']").click()
            newPage.locator(
                "xpath=//label[contains(text(),'产权车位：')]/following-sibling::div/div[2]//input[@placeholder='请选择']").click()
            newPage.locator("li").filter(has_text=re.compile(r"^地上$")).click()
            newPage.locator(
                "xpath=//label[contains(text(),'开发类型：')]/following-sibling::div//input[@placeholder='请选择']").click()
            newPage.get_by_text("前置报盘").click()

    @UIlogging
    def flow_vip_entrust_house(self, newPage: Page) -> None:
        """
        VIP委托-房屋信息填写
        :param newPage:
        :return:
        """
        start, end = time_after(180, 0)  # 租赁180天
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
        newPage.locator("li").filter(has_text=re.compile(r"^银行$")).click()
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
        newPage.locator(
            "xpath=//label[contains(text(),'产权车位：')]/following-sibling::div/div[1]//input[@placeholder='请选择']").click()
        newPage.locator("xpath=(//div[@class='el-scrollbar'])[last()]/div//span[text()='有']").click()
        newPage.locator(
            "xpath=//label[contains(text(),'产权车位：')]/following-sibling::div/div[2]//input[@placeholder='请选择']").click()
        newPage.locator("li").filter(has_text=re.compile(r"^地上$")).click()
        # newPage.locator(
        #     "xpath=//label[contains(text(),'开发类型：')]/following-sibling::div//input[@placeholder='请选择']").click()
        # newPage.get_by_text("前置报盘").click()
        # 前置报盘不影响流程
        qianzhiLoc = "xpath=//label[contains(text(),'开发类型：')]/following-sibling::div//input[@placeholder='请选择']"
        try:
            if newPage.locator(qianzhiLoc).first.is_visible():
                newPage.locator(qianzhiLoc).click(timeout=1000)
                newPage.get_by_text("前置报盘").click()
        except Exception:
            pass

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
        start, end = time_after(40, 0)  # 委托40天
        newPage.get_by_placeholder("请输入委托人姓名").click()
        newPage.get_by_placeholder("请输入委托人姓名").fill(entrust["entrustName"])
        ownerPhoneNumTp = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']")
        ownerPhoneNumTp.click()
        newPage.get_by_text("手机").nth(1).click()
        ownerPhoneNumVl = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='11位手机号码']")
        ownerPhoneNumVl.click()
        ownerPhoneNumVl.fill(ENTRUST_PHONE)
        ownerIdNoTp = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']")
        ownerIdNoTp.click()
        newPage.get_by_text("身份证").nth(3).click()
        ownerIdNoVl = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请输入证件号码']")
        ownerIdNoVl.click()
        ownerIdNoVl.fill(entrust["entrustNo"])

        # 房源委托价格
        newPage.get_by_placeholder("请输入", exact=True).click()
        newPage.get_by_placeholder("请输入", exact=True).fill(entrust["entrustPrice"])
        # 均价监测，没有不影响制作委托
        newPage.wait_for_timeout(timeout=1000)
        self.fill_price_reason_if_exists(newPage)

        newPage.get_by_placeholder("开始日期").click()
        newPage.get_by_placeholder("开始日期").fill(start)
        newPage.get_by_placeholder("结束日期").click()
        newPage.get_by_placeholder("结束日期").fill(end)

    @UIlogging
    def flow_vip_entrust(self, newPage: Page, entrust: dict, cursor: int = 0) -> None:
        """
        VIP-委托信息填写(买卖公用)
        :param newPage:
        :return:
        """
        start, end = time_after(60, cursor)  # 委托60天
        newPage.get_by_placeholder("请输入委托人姓名").click()
        newPage.get_by_placeholder("请输入委托人姓名").fill(entrust["entrustName"])
        ownerPhoneNumTpLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']")
        ownerPhoneNumTpLoc.click()
        newPage.get_by_text("手机").nth(1).click()
        ownerPhoneNumVlLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='11位手机号码']")
        ownerPhoneNumVlLoc.click()
        ownerPhoneNumVlLoc.fill(ENTRUST_PHONE)
        ownerIdNoTpLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请选择']")
        ownerIdNoTpLoc.click()
        newPage.get_by_text("身份证", exact=True).nth(1).click()
        ownerIdNoVlLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerIdNo']/following-sibling::div//input[@placeholder='请输入证件号码']")
        ownerIdNoVlLoc.click()
        ownerIdNoVlLoc.fill(entrust["entrustNo"])

        # 委托价格填写，价格会回写房源挂牌价
        newPage.get_by_placeholder("请输入", exact=True).first.click()
        newPage.get_by_placeholder("请输入", exact=True).first.fill(entrust["entrustPrice"])
        # 均价监测，没有不影响制作委托
        newPage.wait_for_timeout(timeout=1000)
        self.fill_price_reason_if_exists(newPage)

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
        start, end = time_after(40, 0)  # 委托40天
        newPage.get_by_placeholder("请输入委托人姓名").click()
        newPage.get_by_placeholder("请输入委托人姓名").fill(entrust["entrustName"])
        ownerPhoneNumTpLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='请选择']")
        ownerPhoneNumTpLoc.click()
        newPage.locator("li").filter(has_text="手机").nth(1).click()
        ownerPhoneNumVlLoc = newPage.locator(
            "xpath=//label[@for='entrust.ownerPhoneNum']/following-sibling::div//input[@placeholder='11位手机号码']")
        ownerPhoneNumVlLoc.click()
        ownerPhoneNumVlLoc.fill(ENTRUST_PHONE)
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
    def flow_vip_entrust_pay(self, newPage: Page, amount: int, entrust: dict) -> None:
        """
        保证金模块
        :param newPage:
        :param filePath:
        :return:
        """
        # 无保证金不操作
        if amount <= 0:
            return

        amountLoc = newPage.locator(
            "//label[contains(text(),'保证金金额')]/following-sibling::div//input[@placeholder='请输入']")
        amountLoc.click()
        amountLoc.fill(str(amount))
        payNameLoc = newPage.locator(
            "//label[contains(text(),'持卡人姓名')]/following-sibling::div//input[@placeholder='请输入']")
        payNameLoc.click()
        payNameLoc.fill(entrust["holderName"])
        bankNoLoc = newPage.locator(
            "//label[contains(text(),'银行卡号')]/following-sibling::div//input[@placeholder='请输入']")
        bankNoLoc.click()
        bankNoLoc.fill(entrust["bankNo"])
        bankNameLoc = newPage.locator(
            "//label[contains(text(),'银行名称')]/following-sibling::div//input[@placeholder='请选择']")
        bankNameLoc.click()
        newPage.locator("li").filter(has_text="中国建设银行").click()
        bankTypeLoc = newPage.locator(
            "//label[contains(text(),'持卡人类型')]/following-sibling::div//input[@placeholder='请选择']")
        bankTypeLoc.click()
        newPage.get_by_text("公证继承人").click()

    @UIlogging
    def flow_vip_entrust_upload(self, newPage: Page, filePath: str, amount: int) -> None:
        """
        VIP-附件上传 - 无保证金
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

        # 保证金代理人-其他附件
        if amount > 0:
            newPage.locator(
                "//div[@class='display-ib' and not(@style)]//div[@id='upload8']//input[@type='file']").first.set_input_files(
                filePath)
            newPage.wait_for_selector(".loading-box", state="detached", timeout=timeout)
            # 提交委托
            newPage.get_by_role("button", name="提交").click()
            newPage.get_by_role("button", name="继续提交").click()

        # 提交委托
        newPage.get_by_role("button", name="提交", exact=True).click()

    @UIlogging
    def image_vr_uplod(self, newPage: Page, filePath: str, cnt: int, typeName: str, ) -> None:
        """
        实勘流程上传照片
        :param type:
        :return:
        """
        for i in range(cnt):
            newPage.wait_for_load_state("load")
            newPage.locator(
                f"//p[contains(text(),'{typeName}{i + 1}')]/following-sibling::div//input[@type='file']").set_input_files(
                filePath)
            newPage.wait_for_timeout(1000)

    @UIlogging
    def flow_image_vr(self, newPage: Page, filePath: str, vedioPath: str) -> None:
        """
        发起图片VR流程
        :param newPage:
        :return:
        """
        newPage.wait_for_load_state("load")
        newPage.wait_for_timeout(timeout=1000)
        newPage.get_by_role("tab", name="照片及VR").click()
        with newPage.expect_popup() as page_info:
            newPage.get_by_role("button", name="编辑图片和视频").click()

        # 流程页面
        newPage.wait_for_load_state("load")
        newPage.wait_for_timeout(timeout=1000)
        imagePage = page_info.value

        # 获取房屋户型信息，例如："1室1厅0卫"
        house_type_locator = imagePage.locator("//label[contains(text(),'房屋户型')]/following-sibling::div/span")
        house_type_text = house_type_locator.text_content().strip()  # 例如："1室1厅0卫"

        # 解析房屋户型中的厅和卫数量
        room_match = re.search(r'(\d+)室', house_type_text)
        hall_match = re.search(r'(\d+)厅', house_type_text)
        toilet_match = re.search(r'(\d+)卫', house_type_text)

        room_count = int(room_match.group(1)) if room_match else 0
        hall_count = int(hall_match.group(1)) if hall_match else 0
        toilet_count = int(toilet_match.group(1)) if toilet_match else 0

        # 只有当厅数量大于0时才上传客厅图片
        if hall_count > 0:
            imagePage.get_by_text("客厅", exact=True).click()
            self.image_vr_uplod(imagePage, filePath, hall_count, "客厅")
            imagePage.wait_for_timeout(1000)

        # 卧室是必须的，所以总是上传
        imagePage.get_by_text("卧室", exact=True).click()
        self.image_vr_uplod(imagePage, filePath, room_count, "卧室")
        imagePage.wait_for_timeout(1000)

        # 只有当卫数量大于0时才上传卫生间图片
        if toilet_count > 0:
            imagePage.get_by_text("卫生间", exact=True).click()
            self.image_vr_uplod(imagePage, filePath, toilet_count, "卫生间")
            imagePage.wait_for_timeout(1000)

        imagePage.locator("div").filter(has_text=re.compile(r"^.*房屋内部视频视频播放$")).locator(
            "input[type='file']").set_input_files(vedioPath)
        imagePage.wait_for_timeout(3000)
        imagePage.get_by_role("button", name="提交").click()

    @UIlogging
    def flow_agent_apply_print(self, newPage: Page, filePath: str) -> None:
        """
        经纪人申请打印1次
        :param newPage:
        :return:
        """
        self.close_popup(newPage, "我已知晓")
        newPage.get_by_role("button", name="打印协议").click()
        newPage.get_by_role("button", name="去申请").click()
        newPage.get_by_placeholder("请输入打印纸质协议原因").click()
        newPage.get_by_placeholder("请输入打印纸质协议原因").fill("申请打印纸质合同签署委托")
        newPage.locator(
            "//div[@class='display-ib' and not(@style)]//div[@id='upload1']//input[@type='file']").first.set_input_files(
            filePath)
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def flow_agent_operation(self, newPage: Page, property_effective_no: str, trade_type: str = "买卖") -> Page:
        """
        委托功能操作入口
        :param newPage:
        :return:
        """
        # 统一处理：点击房源管理 + 关闭弹框（避免弹框遮挡后续操作）
        self.navigate_to_property_management(newPage)
        newPage.get_by_text("房源委托").click()
        newPage.get_by_role("menuitem", name="委托管理", exact=True).click()
        if trade_type != "买卖":
            newPage.get_by_role("tab", name="出租").click()
        newPage.get_by_role("textbox", name="请输入房源ID").click()
        newPage.get_by_role("textbox", name="请输入房源ID").fill(property_effective_no)
        newPage.get_by_role("button", name="查询").click()
        with newPage.expect_popup() as page_info:
            newPage.get_by_text("查看委托详情").first.click()
        entrutyPage = page_info.value
        entrutyPage.get_by_text("预览并打印").click()
        return entrutyPage
