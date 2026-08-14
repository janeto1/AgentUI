# -*- coding: utf-8 -*-
# @Time : 2025/9/5
# @Author : ruanyf1
import re

import allure
import pytest

from base.BaseTestCase import BaseTestCase
from login.page.model import AgentInfo

"""
全部楼盘P0用例 + 业务动作P0用例
"""


@allure.feature("全部楼盘P0用例检查")
class TestEstateManagerP0(BaseTestCase):

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-全部楼盘P0用例检查")
    def test_agent_estate_manager(self, login, estateMan, proEmployee: AgentInfo) -> None:
        """
        经纪人楼盘P0用例检查
        :param agent_session:
        :return:
        """
        with allure.step("- 经纪人登录"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            self.register_logout_cleanup(login, loginPage, proEmployee.agentName, proEmployee.agentRole)

        with allure.step("- 打开全部楼盘我的责任盘"):
            estateMan.my_responsibility()
            login.check_page(loginPage)

        with allure.step("- 检查组别责任盘页面"):
            login.select_by_role(loginPage, "menuitem", "组别责任盘")
            login.check_page(loginPage)

        with allure.step("- 检查全部楼盘页面"):
            login.select_by_role(loginPage, "menuitem", "全部楼盘")
            login.check_page(loginPage)

        with allure.step("- 打开第一个楼盘详情，并检查页面"):
            estatePage = estateMan.chocie_first_estate(channel="agent")
            login.check_page(estatePage)
            login.close_page(estatePage)

        with allure.step("- 检查小区挂牌页面"):
            login.select_by_role(loginPage, "menuitem", "小区挂牌")
            login.check_page(loginPage)

        with allure.step("- 检查楼盘看板"):
            login.select_by_role(loginPage, "menuitem", "楼盘看板")
            login.check_page(loginPage)

        with allure.step("- 经纪人登出"):
            login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-全部楼盘P0用例检查")
    def test_zj_estate_manager(self, login, homePage, estateMan, proEmployee: AgentInfo) -> None:
        """
        总监全部楼盘P0用例检查
        :param zj_session:
        :return:
        """
        with allure.step("- 总监登录"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            role = proEmployee.zjRole
            self.register_logout_cleanup(login, loginPage, proEmployee.zjName, proEmployee.zjRole)

        with allure.step("- 打开楼盘管理-全部楼盘"):
            homePage.manager_locator_home_page(loginPage, role)
            estateMan.open_estate_manager()
            login.select_by_text(loginPage, "全部楼盘")
            login.check_page(loginPage)

        with allure.step("- 打开第一个楼盘详情，并检查页面"):
            estatePage = estateMan.chocie_first_estate(channel="manager")
            login.check_page(estatePage)
            login.close_page(estatePage)

        with allure.step("- 打开楼盘管理-我的责任盘"):
            login.select_by_text(loginPage, "我的责任盘")
            login.check_page(loginPage)

        with allure.step("- 打开楼盘管理-责任盘看板"):
            login.select_by_text(loginPage, "责任盘看板")
            login.check_page(loginPage)

        with allure.step("- 总监登出"):
            login.logout_manager(proEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-业务动作P0用例")
    def test_shop_action_page(self, login, custEmployee: AgentInfo):
        """
        业务动作P0用例
        :param login:
        :param custEmployee:
        :return:
        """
        with allure.step("- 店长登录"):
            loginPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, custEmployee.shopRole)
            self.register_logout_cleanup(login, loginPage, custEmployee.shopName, custEmployee.shopRole)

        with allure.step("- 业务动作-房源跟进"):
            login.select_by_text(loginPage, "业务动作")
            login.check_page(loginPage)

        with allure.step("- 业务动作-客源跟进"):
            login.select_by_role(loginPage, "menuitem", "客源跟进")
            login.check_page(loginPage)

        with allure.step("- 业务动作-带看记录"):
            login.select_by_role(loginPage, "menuitem", "带看记录")
            login.check_page(loginPage)

        with allure.step("- 业务动作-拜访管理"):
            login.select_by_role(loginPage, "menuitem", "拜访管理")
            login.check_page(loginPage)

        with allure.step("- 业务动作-空看管理"):
            login.select_by_role(loginPage, "menuitem", "空看管理")
            login.check_page(loginPage)

        with allure.step("- 业务动作-上架记录"):
            login.select_by_role(loginPage, "menuitem", "上架记录")
            login.check_page(loginPage)

        with allure.step("- 业务动作-改价记录"):
            login.select_by_role(loginPage, "menuitem", "改价记录")
            login.check_page(loginPage)

        with allure.step("- 业务动作-人员盘点"):
            login.select_by_role(loginPage, "menuitem", "人员盘点")
            login.check_page(loginPage)

        with allure.step("- 业务动作-丢盘述职"):
            login.select_by_role(loginPage, "menuitem", "丢盘述职")
            login.check_page(loginPage)

        with allure.step("- 业务动作-向上向善"):
            login.select_by_role(loginPage, "menuitem", "向上向善")
            login.check_page(loginPage)

        with allure.step("- 店长登出"):
            login.logout_agent(custEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-动作管理P0用例")
    def test_zj_action_page(self, login, homePage, proSearch, estateMan, custEmployee: AgentInfo):
        """
        总监动作管理检查
        :param zj_session:
        :return:
        """
        with allure.step("- 总监登录"):
            loginPage = login.agent_login(custEmployee.zjAcct, custEmployee.zjPwd, custEmployee.zjRole)
            role = custEmployee.zjRole
            self.register_logout_cleanup(login, loginPage, custEmployee.zjName, custEmployee.zjRole)

        with allure.step("- 检查丢盘述职"):
            homePage.manager_locator_home_page(loginPage, role)
            proSearch.navigate_to_property_management(loginPage, exact=False)
            login.select_by_text(loginPage, "丢盘述职")
            login.check_page(loginPage)

        with allure.step("- 检查动作管理-跟进管理-房源跟进"):
            login.select_by_text(loginPage, "动作管理")
            login.select_by_text(loginPage, "跟进管理")
            login.check_page(loginPage)

        with allure.step("- 检查动作管理-跟进管理-客源跟进"):
            login.select_by_text(loginPage, "客源跟进")
            login.check_page(loginPage)

        with allure.step("- 检查动作管理-带看管理"):
            login.select_by_text(loginPage, "带看管理")
            login.check_page(loginPage)
            feedbackPage, takeLookNo = estateMan.check_take_look_feedback(loginPage)
            if feedbackPage:
                # 一级校验：反馈页无错误关键字
                login.check_page(feedbackPage)
                # 校验带看房源关键信息（动态数字用正则断言）
                loc_check1 = feedbackPage.locator(":has-text('万元'):has-text('室'):has-text('厅')").first
                loc_check2 = feedbackPage.get_by_text(re.compile(r"共计.*\d+.*套带看房源")).first

                try:
                    loc_check1.wait_for(state="visible", timeout=5000)
                    loc_check2.wait_for(state="visible", timeout=5000)
                except TimeoutError:
                    if not loc_check1.is_visible():
                        assert False, f"带看编号[{takeLookNo}]反馈页未匹配到带看房源格式（万元...N室N厅），需检查带看数据"
                    if not loc_check2.is_visible():
                        assert False, f"带看编号[{takeLookNo}]反馈页未匹配到带看房源统计（共计 N 套带看房源）,需检查带看数据"
                login.close_page(feedbackPage)

        with allure.step("- 检查动作管理-向上向善"):
            login.select_by_text(loginPage, "向上向善")
            login.check_page(loginPage)

        with allure.step("- 检查动作管理-拜访管理"):
            login.select_by_text(loginPage, "拜访管理")
            login.check_page(loginPage)

        with allure.step("- 检查动作管理-改价记录"):
            login.select_by_text(loginPage, "改价记录")
            login.check_page(loginPage)

        with allure.step("- 检查动作管理-空看管理"):
            if login.is_element_exists("text=空看管理"):
                login.select_by_text(loginPage, "空看管理")
            else:
                login.select_by_text(loginPage, "空看记录")
            login.check_page(loginPage)

        with allure.step("- 总监登出"):
            login.logout_manager(custEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-房源委托P0用例")
    def test_shop_property_entrust(self, login, proSearch, proEmployee: AgentInfo):
        """
        店长房源委托目录页面检查
        :param login:
        :param proEmployee:
        :return:
        """
        with allure.step("- 店长登录"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            self.register_logout_cleanup(login, loginPage, proEmployee.shopName, proEmployee.shopRole)

        with allure.step("- 房源管理-房源委托"):
            proSearch.navigate_to_property_management(loginPage)
            login.select_by_text(loginPage, "房源委托")
            login.check_page(loginPage)

        with allure.step("- 房源委托-委托管理"):
            login.select_by_role(loginPage, "menuitem", "委托管理", True)
            login.check_page(loginPage)

        with allure.step("- 房源委托-委托管理-出租"):
            login.select_by_role(loginPage, "tab", "出租")
            login.check_page(loginPage)

        with allure.step("- 房源委托-保证金管理"):
            login.select_by_role(loginPage, "menuitem", "保证金管理")
            login.check_page(loginPage)

        with allure.step("- 房源委托-保证金管理-保证金回款"):
            login.select_by_role(loginPage, "tab", "保证金回款")
            login.check_page(loginPage)

        with allure.step("- 房源委托-钥匙管理"):
            login.select_by_role(loginPage, "menuitem", "钥匙管理")
            login.check_page(loginPage)

        with allure.step("- 房源委托-业主委托管理"):
            login.select_by_role(loginPage, "menuitem", "业主委托管理")
            login.check_page(loginPage)

        with allure.step("- 店长登出"):
            login.logout_agent(proEmployee.shopName, loginPage)
