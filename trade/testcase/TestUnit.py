# -*- coding: utf-8 -*-
# @Time : 2025/8/31
# @Author : ruanyf1
"""
上架二手房源+挂牌委托
"""
import allure
import pytest

from login.page.model import AgentInfo
from setting import HOME_ENV_URL
from utils.BaseTool import file_path

image_path = file_path('property', 'data', 'upload.png')


@allure.feature("测试")
class TestUnit:

    def test_check(self, login, anyuan, custEmployee: AgentInfo) -> None:
        """
        单元测试
        """
        loginPage = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, custEmployee.agentRole)
        loginPage.get_by_text("交易管理").click()
        with loginPage.expect_popup() as page1_info:
            loginPage.get_by_text("MT3100025092600023").click()
        page1 = page1_info.value
        page1.get_by_role("button", name="操作").click()
        with page1.expect_popup() as page2_info:
            page1.get_by_role("menuitem", name="上传签字合同").click()
        newPage = page2_info.value
        newPage.wait_for_timeout(2000)
        newPage.get_by_placeholder("请选择日期").click()
        newPage.get_by_placeholder("请选择日期").fill("2025-09-26")
        newPage.pause()
        newPage.get_by_text("材料编号：").click()
        newPage.locator("input[type='file']").set_input_files(image_path)

        material_text = newPage.locator("div.upload-item-name").text_content()
        material_number = material_text.split("：")[-1].strip()

        newPage.get_by_text("输入材料编号上传").click()
        newPage.get_by_placeholder("请输入材料编号").click()
        newPage.get_by_placeholder("请输入材料编号").fill(material_number)
        newPage.get_by_role("dialog", name="输入材料编号上传").locator("input[type='file']").set_input_files(image_path)
        newPage.get_by_role("button", name="确认上传").click()
        newPage.get_by_role("button", name="发起签字审批").click()
        newPage.get_by_role("button", name="确认").click()
