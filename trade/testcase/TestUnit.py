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


@allure.feature("测试")
class TestUnit:

    # @pytest.mark.parametrize("customer_sale_no", [{"phone": "13611677664"}],
    #                          indirect=True)
    def test_check_common_entrust(self, login, anyuan, custEmployee: AgentInfo) -> None:
        """
        单元测试
        """
        loginPage = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, HOME_ENV_URL)
        login.check_page(loginPage)
        login.select_by_text(loginPage, "交易管理")
        login.select_by_role(loginPage, "menuitem", "二手交易")
        pageDetail = anyuan.choice_first_trade(loginPage, "MT31")
        pageDetail.wait_for_timeout(2000)
        login.close_page(pageDetail)
        login.logout_agent(custEmployee.agentName, loginPage)
