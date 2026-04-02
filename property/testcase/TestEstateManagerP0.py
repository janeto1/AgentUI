# -*- coding: utf-8 -*-
# @Time : 2025/9/5
# @Author : ruanyf1
import allure
import pytest

from login.page.model import AgentInfo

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
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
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
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            estateMan.open_estate_manager()
            login.select_by_text(loginPage, "全部楼盘")
            login.check_page(loginPage)

        with allure.step("2.打开第一个楼盘详情，并检查页面"):
            estatePage = estateMan.chocie_first_estate(channel="manager")
            login.check_page(estatePage)
            login.close_page(estatePage)

        with allure.step("3.打开楼盘管理-我的责任盘"):
            login.select_by_text(loginPage, "我的责任盘")
            login.check_page(loginPage)

        with allure.step("4.打开楼盘管理-责任盘看板"):
            login.select_by_text(loginPage, "责任盘看板")
            login.check_page(loginPage)

        login.logout_manager(proEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-业务动作P0用例")
    def test_shop_action_page(self,
                              login,
                              custEmployee: AgentInfo):
        """
        业务动作P0用例
        :param login:
        :param custEmployee:
        :return:
        """
        with allure.step("1.业务动作-房源跟进"):
            loginPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, custEmployee.shopRole)
            login.select_by_text(loginPage, "业务动作")
            login.check_page(loginPage)

        with allure.step("2.业务动作-客源跟进"):
            login.select_by_role(loginPage, "menuitem", "客源跟进")
            login.check_page(loginPage)

        with allure.step("3.业务动作-带看记录"):
            login.select_by_role(loginPage, "menuitem", "带看记录")
            login.check_page(loginPage)

        with allure.step("4.业务动作-拜访管理"):
            login.select_by_role(loginPage, "menuitem", "拜访管理")
            login.check_page(loginPage)

        with allure.step("5.业务动作-上架记录"):
            login.select_by_role(loginPage, "menuitem", "上架记录")
            login.check_page(loginPage)

        with allure.step("6.业务动作-改价记录"):
            login.select_by_role(loginPage, "menuitem", "改价记录")
            login.check_page(loginPage)

        # with allure.step("7.业务动作-人员盘点"):
        #     login.select_by_role(loginPage, "menuitem", "人员盘点")
        #     login.check_page(loginPage)

        with allure.step("7.业务动作-丢盘述职"):
            login.select_by_role(loginPage, "menuitem", "丢盘述职")
            login.check_page(loginPage)

        with allure.step("8.业务动作-向上向善"):
            login.select_by_role(loginPage, "menuitem", "向上向善")
            login.check_page(loginPage)

        with allure.step("9.登出系统"):
            login.logout_agent(custEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-动作管理P0用例")
    def test_zj_action_page(self,
                            login,
                            proSearch,
                            proDetail,
                            proEmployee: AgentInfo):
        """
        总监动作管理检查
        :param login:
        :param proSearch:
        :param proDetail:
        :param proEmployee:
        :return:
        """
        with allure.step("1.检查丢盘述职"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            login.select_by_text(loginPage, "房源管理")
            login.select_by_text(loginPage, "丢盘述职")
            login.check_page(loginPage)

        with allure.step("2.检查动作管理-跟进管理-房源跟进"):
            login.select_by_text(loginPage, "动作管理")
            login.select_by_text(loginPage, "跟进管理")
            login.check_page(loginPage)

        with allure.step("3.检查动作管理-跟进管理-客源跟进"):
            login.select_by_text(loginPage, "客源跟进")
            login.check_page(loginPage)

        with allure.step("4.检查动作管理-带看管理"):
            login.select_by_text(loginPage, "带看管理")
            login.check_page(loginPage)

        # with allure.step("5.检查动作管理-上架记录"):
        #     login.select_by_text(loginPage, "上架记录")
        #     login.check_page(loginPage)

        with allure.step("6.检查动作管理-向上向善"):
            login.select_by_text(loginPage, "向上向善")
            login.check_page(loginPage)

        with allure.step("7.检查动作管理-拜访管理"):
            login.select_by_text(loginPage, "拜访管理")
            login.check_page(loginPage)

        with allure.step("8.检查动作管理-改价记录"):
            login.select_by_text(loginPage, "改价记录")
            login.check_page(loginPage)

        with allure.step("9.登出系统"):
            login.logout_manager(proEmployee.zjName, loginPage)
