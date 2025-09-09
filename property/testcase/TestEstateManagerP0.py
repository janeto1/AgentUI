# -*- coding: utf-8 -*-
# @Time : 2025/9/5
# @Author : ruanyf1
"""
全部楼盘P0用例
"""
import allure
import pytest

from login.page.model import AgentInfo
from setting import HOME_ENV_URL


@allure.feature("全部楼盘P0用例检查")
class TestEstateManagerP0:

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("全部楼盘P0用例检查")
    @pytest.mark.run(order=1)
    def test_all_estate_manager(self,
                                login,
                                estateMan,
                                proEmployee: AgentInfo) -> None:
        with allure.step("1.打开全部楼盘我的责任盘"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, HOME_ENV_URL)
            estateMan.my_responsibility()
            login.check_page(loginPage)

        with allure.step("2.检查组别责任盘页面"):
            login.select_by_role(loginPage, "menuitem", "组别责任盘")
            login.check_page(loginPage)

        with allure.step("3.检查全部楼盘页面"):
            login.select_by_role(loginPage, "menuitem", "全部楼盘")
            login.check_page(loginPage)

        with allure.step("4.打开第一个楼盘详情，并检查页面"):
            estatePage = estateMan.chocie_first_estate()
            login.check_page(estatePage)
            login.close_page(estatePage)

        with allure.step("5.检查楼盘看板"):
            login.select_by_role(loginPage, "menuitem", "楼盘看板")
            login.check_page(loginPage)

        login.logout_agent(proEmployee.agentName, loginPage)
