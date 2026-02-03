# -*- coding: utf-8 -*-
# @Time : 2025/8/21
# @Author : ruanyf1
import re
from urllib.parse import unquote

from playwright.async_api import Page

from base.BasePage import BasePage
from setting import *
from utils.BaseTool import match_url_value
from utils.DataHanding import DataHandler
from utils.LoggerDecorator import UIlogging
from utils.ReMatch import match_value
from utils.TimeTool import now_str, next_monday


class FlowCenter(BasePage):
    def __init__(self, page: Page):
        self.page = page

    @UIlogging
    def open_flow_menu(self, newPage: Page):
        """
        打开流程中心菜单
        :param newPage:
        :return:
        """
        newPage.get_by_text("流程中心", exact=True).click()

    @UIlogging
    def flow_center_mananger(self, newPage: Page):
        """
        管理后台流程中心
        :param newPage:
        :return:
        """
        newPage.get_by_role("complementary").locator("div").filter(has_text="流程中心").click()
        newPage.get_by_role("menuitem", name="待我处理").click()

    @UIlogging
    def flow_center(self, newPage: Page, flow_type: str, key_word: str) -> None:
        """
        经纪人空间流程中心
        :param list_name: 待我处理、我已处理、我发起的、抄送我的
        :param flow_type:流程类型
        :param key_word: 挂牌委托、VIP委托
        :return:
        """
        newPage.get_by_placeholder("可输入标题、摘要").click()
        newPage.get_by_placeholder("可输入标题、摘要").fill(key_word)
        newPage.get_by_text(flow_type, exact=False).click()
        newPage.get_by_role("button", name="查询").click()
        newPage.wait_for_timeout(1000)

        for frame in newPage.frames:
            # print("Frame URL:", frame.url)
            locator = frame.get_by_text(key_word).nth(0)
            newPage.wait_for_timeout(1000)
            if locator.count() > 0:
                with newPage.expect_popup() as popup_info:
                    locator.first.click()
                flowAuditPage = popup_info.value
        self.check_page(flowAuditPage)
        return flowAuditPage

    @UIlogging
    def flow_center_audit_base(self, newPage: Page, role: str, key_word: str) -> None:
        """
        通用审核流程，用于选择审核结果 + 审核信息录入 + 提交，经纪人空间
        :param newPage:
        :param role:
        :param key_word: 流程关键字
        :return:
        """
        # 流程在店长环节记录mainInfoId
        currUrl = self.get_curr_url(newPage)
        pattern = r'mainInfoId=([^&]*)'
        mainInfoId = match_url_value(pattern, currUrl)
        DataHandler.write_data_to_file("mainInfoId", mainInfoId, key_word)
        newPage.get_by_role("radio", name="通过").click()
        newPage.get_by_placeholder("请填写审批意见").click()
        newPage.get_by_placeholder("请填写审批意见").fill(f"{role}信息审核通过")
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def flow_center_trade_audit_base(self, newPage: Page, role: str, key_word: str) -> None:
        """
        通用审核流程，用于选择审核结果 + 审核信息录入 + 交易流程审批 + 经纪人空间
        :param newPage:
        :param role:
        :param key_word: 流程关键字
        :return:
        """
        # 流程在店长环节记录mainInfoId
        currUrl = self.get_curr_url(newPage)
        pattern = r'mainInfoId=([^&]*)'
        mainInfoId = match_url_value(pattern, currUrl)
        DataHandler.write_data_to_file("mainInfoId", mainInfoId, key_word)
        newPage.locator("label").filter(has_text="通过").locator("span").nth(1).click()
        newPage.get_by_placeholder("请填写审批意见").click()
        newPage.get_by_placeholder("请填写审批意见").fill(f"{role}信息审核通过")
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def flow_center_audit_manager(self, newPage: Page, role: str) -> None:
        """
        通用审核流程，用于选择审核结果 + 审核信息录入 + 提交，管理后台
        :param newPage:
        :return:
        """
        newPage.get_by_role("radio", name="通过").click()
        newPage.get_by_role("textbox", name="请填写审批意见").click()
        newPage.get_by_role("textbox", name="请填写审批意见").fill(f"{role}信息审核通过")
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def flow_center_trade_audit_manager(self, newPage: Page, role: str) -> None:
        """
        通用审核流程，用于选择审核结果 + 审核信息录入 + 交易流程审批 + 管理后台
        :param newPage:
        :return:
        """
        newPage.locator("label").filter(has_text="通过").locator("span").nth(1).click()
        newPage.get_by_placeholder("请填写审批意见").click()
        newPage.get_by_placeholder("请填写审批意见").fill(f"{role}信息审核通过")
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def chocie_first_flow(self, newPage: Page, account: str) -> None:
        """
        筛选列表的第一条流程
        :param newPage:
        :return:
        """
        # 因iframe动态生成结构，所以默认按照文字匹配，当前默认关键字取年份
        newPage.wait_for_load_state(state="load")
        newPage.wait_for_timeout(1000)
        flowAuditPage = None
        # yearStr = now_str(fmt="%Y")
        # findStr = "委托申请"
        # 域账号取消
        for frame in newPage.frames:
            locator = frame.get_by_text(account)
            newPage.wait_for_timeout(500)
            if locator.count() > 0:
                with newPage.expect_popup() as popup_info:
                    locator.first.click()
                flowAuditPage = popup_info.value
        return flowAuditPage

    @UIlogging
    def apply_qingjia_flow(self, newPage: Page, image_path: str) -> None:
        """
        申请请假流程
        :param newPage:
        :return:
        """

        newPage.goto(f"{FLOW_CENTER_URL}flowEntry")
        with newPage.expect_popup() as page_info:
            newPage.get_by_text("请假申请").first.click()
        applyPage = page_info.value
        applyPage.get_by_text("请选择请假类型").click()
        applyPage.get_by_role("option", name="事假").click()
        applyPage.get_by_label("开始日期：").first.click()
        applyPage.get_by_label("开始日期：").fill(next_monday())
        applyPage.get_by_text("开始时间：").click()
        applyPage.get_by_role("option", name="09:00:").click()
        applyPage.get_by_label("结束日期：").click()
        applyPage.get_by_label("结束日期：").fill(next_monday())
        applyPage.get_by_text("结束时间：").click()
        applyPage.get_by_text("18:00:").click()
        applyPage.locator("xpath=//input[@type='file']").first.set_input_files(image_path)
        applyPage.get_by_placeholder("请输入事由").fill("请忽略该流程的审批，此条数据为UI自动化测试冒烟数据")
        applyPage.get_by_role("button", name="提交").click()

    @UIlogging
    def select_applied_flow(self, newPage: Page, key_word: str) -> None:
        """
        查看我发起的流程
        :param newPage:
        :return:
        """
        newPage.get_by_role("menubar").get_by_text("我发起的").click()
        newPage.get_by_placeholder("可输入标题、摘要").click()
        newPage.get_by_placeholder("可输入标题、摘要").fill(key_word)
        newPage.get_by_role("button", name="查询").click()

    @UIlogging
    def undo_applied_flow(self, newPage: Page, key_word: str) -> None:
        """
        撤销我发起的流程
        :param newPage:
        :return:
        """
        currUrl = self.get_curr_url(newPage)
        pattern = r'mainInfoId=([^&]*)'
        mainInfoId = match_url_value(pattern, currUrl)
        DataHandler.write_data_to_file("mainInfoId", mainInfoId, key_word)
        newPage.get_by_role("button", name="撤回流程").click()
        newPage.get_by_role("button", name="确定").click()
