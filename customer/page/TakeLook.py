# -*- coding: utf-8 -*-
# @Time : 2026/1/14
# @Author : ruanyf1
import re

from playwright.async_api import Page

from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging
from utils.TimeTool import now_str

"""
客源带看
"""


class TakeLook(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def start_take_look(self, newPage: Page, property_efftive_no: str) -> Page:
        """
        经纪人发起约带看
        :param newPage:
        :return:
        """
        # 打开约看页面：点击"发起带看"后存在两种业务场景，需分流处理
        # 场景1（无历史带看记录）：点击"发起带看"直接打开新页面(popup)
        # 场景2（有历史带看记录）：点击"发起带看"打开弹框，弹框底部"直接预约带看"按钮才打开新页面
        try:
            # 优先尝试场景1：expect_popup 包裹"发起带看"点击
            with newPage.expect_popup(timeout=2000) as page_info:
                newPage.get_by_text("发起带看").nth(1).click()
            yuekan = page_info.value
        except Exception:
            # 场景2：点击"发起带看"已打开弹框，再点击"直接预约带看"打开新页面
            newPage.get_by_role("button", name="直接预约带看").wait_for(state="visible", timeout=2000)
            with newPage.expect_popup() as page_info:
                newPage.get_by_role("button", name="直接预约带看").click()
            yuekan = page_info.value

        # 填写带看信息
        yuekan.get_by_placeholder("选择带看日期").fill(now_str("%Y-%m-%d"))
        yuekan.get_by_placeholder("选择带看日期").press("Tab")
        yuekan.get_by_placeholder("选择带看时间").click()
        yuekan.get_by_placeholder("选择带看时间").fill("10:00")
        yuekan.get_by_placeholder("请输入", exact=True).click()
        yuekan.get_by_placeholder("请输入", exact=True).fill("见面地址")
        # yuekan.get_by_placeholder("请选择陪看人").click()
        # yuekan.locator("xpath=(//div[@class='el-scrollbar'])[last()]//li[1]").click()

        # 选1套房子
        yuekan.get_by_role("button", name="去配房").click()
        yuekan.get_by_role("tab", name="全部房源").click()
        yuekan.get_by_placeholder("请输入房源编号").click()
        yuekan.get_by_placeholder("请输入房源编号").fill(property_efftive_no)
        yuekan.get_by_role("button", name="搜索").click()
        yuekan.locator("xpath=//div[@class='tl-list']/div/div[1]//label[@class='el-checkbox']").click()
        yuekan.get_by_role("button", name="添加").click()
        yuekan.get_by_role("button", name="提交").click()

        # 优化-取新增房源测试
        # yuekan.locator("xpath=//div[@class='tl-list']/div/div[2]//label[@class='el-checkbox']").click()
        # yuekan.locator("xpath=//div[@class='tl-list']/div/div[3]//label[@class='el-checkbox']").click()
        # yuekan.get_by_role("button", name="发起约带看").click()

        return yuekan

    @UIlogging
    def fill_take_look_content(self, contentPage: Page, file_path: str) -> Page:
        """
        经纪人补充约带看内容
        :param newPage:
        :return:
        """

        # 打开补充页面
        # with newPage.expect_popup() as page_info:
        #     newPage.get_by_role("button", name="带看反馈录入").click()
        # contentPage = page_info.value

        # 编辑左侧房源信息（20260708 带看功能变更更新）
        contentPage.get_by_role("radio", name="看中", exact=True).first.click()
        remarkLoc = contentPage.get_by_placeholder("带看完成后，该房源内将自动生成一条跟进，备注字数≥10").first
        remarkLoc.click()
        remarkLoc.fill("第1套房子看中了，客户很满意，业主也很满意，成交概览很高。注：自动化测试备注")

        # contentPage.locator("xpath=//span[text()='房源方陪看人：']/following-sibling::div//input").first.click()
        # contentPage.locator("xpath=(//div[@class='el-scrollbar'])[last()]//li[1]").click()
        # contentPage.locator("li").get_by_placeholder("请输入备注").first.click()
        # contentPage.locator("li").get_by_placeholder("请输入备注").first.fill(
        #     "第1套房子看中了，客户很满意，业主也很满意，成交概览很高。注：自动化测试备注")

        # 优化-取新增房源测试
        # contentPage.get_by_role("radio", name="看中", exact=True).nth(1).click()
        # contentPage.locator("xpath=//span[text()='房源方陪看人：']/following-sibling::div//input").nth(1).click()
        # contentPage.locator("xpath=(//div[@class='el-scrollbar'])[last()]//li[1]").click()
        # contentPage.locator("li").get_by_placeholder("请输入备注").nth(1).click()
        # contentPage.locator("li").get_by_placeholder("请输入备注").nth(1).fill(
        #     "第2套房子看中了，客户很满意，业主也很满意，成交概览很高。注：自动化测试备注")
        #
        # contentPage.get_by_role("radio", name="看中", exact=True).nth(2).click()
        # contentPage.locator("xpath=//span[text()='房源方陪看人：']/following-sibling::div//input").nth(2).click()
        # contentPage.locator("xpath=(//div[@class='el-scrollbar'])[last()]//li[1]").click()
        # contentPage.locator("li").get_by_placeholder("请输入备注").nth(2).click()
        # contentPage.locator("li").get_by_placeholder("请输入备注").nth(2).fill(
        #     "第3套房子看中了，客户很满意，业主也很满意，成交概览很高。注：自动化测试备注")

        # 填写右侧附件及反馈
        contentPage.wait_for_timeout(timeout=500)
        contentPage.locator("xpath=//div[@class='upload-demo']//input").set_input_files(file_path)
        contentPage.wait_for_timeout(timeout=1000)

        rebackLoc = contentPage.get_by_placeholder("请输入反馈总结（至少10字）")
        rebackLoc.click()
        rebackLoc.fill("所有带看的房子都很满意，业主房东都很配合，成交意向很高，预计最近一周会成交。")
        contentPage.wait_for_timeout(timeout=500)
        contentPage.get_by_role("button", name="提交").click()
        contentPage.get_by_role("button", name="确认提交").click()

    @UIlogging
    def take_look_audit(self, newPage: Page, dkNum: str, file_path: str) -> Page:
        """
        带看审核
        :param newPage:
        :return:
        """
        newPage.get_by_text("业务动作").click()
        newPage.get_by_role("menuitem", name="带看记录").click()
        newPage.locator("div").filter(has_text=re.compile(r"^带看单编号$")).get_by_placeholder("请输入").fill(dkNum)
        newPage.get_by_role("button", name="查询").click()
        with newPage.expect_popup() as page_info:
            newPage.get_by_text("带看审核").first.click()
        auditPage = page_info.value

        auditPage.locator("div").filter(has_text=re.compile(r"^回访方式.*")).get_by_placeholder("请选择").click()
        auditPage.locator("li").filter(has_text="动作").click()
        auditPage.locator("xpath=//input[@class='el-upload__input']").set_input_files(file_path)
        auditPage.wait_for_timeout(timeout=1000)
        remarkLoc = auditPage.locator("div").filter(has_text=re.compile(r"^0/500$")).get_by_placeholder(
            "请输入反馈总结（至少10字）")
        remarkLoc.click()
        remarkLoc.fill("店长审核通过，这个是一条有效的带看。自动化测试审批通过。")

        auditPage.get_by_role("radio", name="有效带看").click()
        auditPage.wait_for_timeout(timeout=500)
        auditPage.get_by_role("button", name="提交").click()
        self.wait_for_alert(auditPage, '操作成功')
        return auditPage
