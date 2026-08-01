# -*- coding: utf-8 -*-
# @Time : 2026/7/28
# @Author : ruanyf1

import re

import allure
import pytest

from base.BaseTestCase import BaseTestCase
from login.page.model import AgentInfo


@allure.feature("房源P0用例检查")
class TestUnitCaseP0(BaseTestCase):

    # @pytest.mark.P4
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-二手房源详情P0用例")
    def test_zj_ershou_property_detail(self, login, homePage, proSearch, proDetail, proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param pro_zj:
        :return:
        """
        with allure.step("- 总监登录"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            role = proEmployee.zjRole
            self.register_logout_cleanup(login, loginPage, proEmployee.zjName, proEmployee.zjRole)

        with allure.step("- 检查二手-选择我的房源第一套房源"):
            homePage.manager_locator_home_page(loginPage, role)
            proSearch.navigate_to_property_management(loginPage, exact=False)
            login.select_by_role(loginPage, "menuitem", "房源列表")
            proSearch.select_by_text(loginPage, "二手房源", False)
            proSearch.select_sale_property_list(loginPage)
            proDetailPage = proSearch.choice_first_property()
            self.register_page_cleanup(proDetailPage)
            login.check_page(proDetailPage)


        with allure.step("- 检查二手-房源详情-拨打跟进"):
            phoneNum, times_exhausted = proDetail.manager_properyty_detail_follow(proDetailPage)
            if times_exhausted:
                # 真实号码次数用尽，页面仅展示脱敏号码，无法校验明文，仅确认脱敏格式
                assert re.search(r'\d{3}\*{4}\d{4}', phoneNum.strip()), f"次数用尽时未返回脱敏号码: {phoneNum}"
            else:
                # 正常获取明文号码，进行功能验证
                assert re.search(r'\d{7,15}', phoneNum.strip()), f"真实号码未正常获取（非明文）: {phoneNum}"


        with allure.step("- 清理数据"):
            login.close_page(proDetailPage)

        with allure.step("- 总监登出"):
            login.logout_manager(proEmployee.zjName, loginPage)