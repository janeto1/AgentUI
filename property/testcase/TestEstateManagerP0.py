# -*- coding: utf-8 -*-
# @Time : 2025/9/5
# @Author : ruanyf1
import allure
import pytest

from login.page.model import AgentInfo
from setting import HOME_ENV_URL
"""
全部楼盘P0用例
经纪人空间：
    功能菜单：我的责任盘、组别责任盘、全部楼盘、楼盘看板、全部楼盘详情页
    角色：经纪人、店长

管理后台：
    功能菜单：我的责任盘、组别责任盘、全部楼盘、全部楼盘详情页
    角色：总监
"""

@allure.feature("全部楼盘P0用例检查")
class TestEstateManagerP0:

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-全部楼盘P0用例检查")
    @pytest.mark.run(order=1)
    def test_agent_estate_manager(self,
                                  login,
                                  estateMan,
                                  proEmployee: AgentInfo) -> None:
        """
        经纪人楼盘P0用例检查
        :param login:
        :param estateMan:
        :param proEmployee:
        :return:
        """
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
            estatePage = estateMan.chocie_first_estate(channel="agent")
            login.check_page(estatePage)
            login.close_page(estatePage)

        with allure.step("5.检查楼盘看板"):
            login.select_by_role(loginPage, "menuitem", "楼盘看板")
            login.check_page(loginPage)
        login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-全部楼盘P0用例检查")
    @pytest.mark.run(order=2)
    def test_zj_estate_manager(self,
                                    login,
                                    estateMan,
                                    proEmployee: AgentInfo) -> None:
        """
        总监全部楼盘P0用例检查
        :param login:
        :param estateMan:
        :param proEmployee:
        :return:
        """
        with allure.step("1.打开楼盘管理-全部楼盘"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, HOME_ENV_URL)
            login.close_popup(loginPage, "Close")
            login.close_duty_popup(loginPage)
            estateMan.open_estate_manager()
            login.select_by_text(loginPage, "全部楼盘")
            login.check_page(loginPage)

        with allure.step("2.打开第一个楼盘详情，并检查页面"):
            estatePage = estateMan.chocie_first_estate(channel="manager")
            login.check_page(estatePage)
            login.close_page(estatePage)

        with allure.step("1.打开楼盘管理-我的责任盘"):
            login.select_by_text(loginPage, "我的责任盘")
            login.check_page(loginPage)

        login.logout_manager(proEmployee.zjName, loginPage)
