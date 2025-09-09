# -*- coding: utf-8 -*-
# @Time : 2025/9/8
# @Author : ruanyf1

"""
客源P0用例检查
"""
import allure
import pytest

from login.page.model import AgentInfo
from setting import HOME_ENV_URL


@allure.feature("客源P0用例检查")
class TestCustomerCheckP0:
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("客源列表P0用例")
    @pytest.mark.run(order=1)
    def test_customer_search(self,
                             login,
                             custSearch,
                             custEmployee: AgentInfo):
        """
        检查客源搜索
        :param login_page:
        :return:
        """
        with allure.step("1.检查录入客源"):
            loginPage = login.login_agent(custEmployee.agentAcct, custEmployee.agentPwd, HOME_ENV_URL)
            login.select_by_text("客源管理")
            login.select_by_role(loginPage, "menuitem", "录入客户")
            login.check_page(loginPage)

        with allure.step("2.检查我的私客"):
            login.select_by_role(loginPage, "menuitem", "我的私客")
            login.check_page(loginPage)

