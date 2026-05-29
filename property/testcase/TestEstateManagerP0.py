# -*- coding: utf-8 -*-
# @Time : 2025/9/5
# @Author : ruanyf1
import allure
import pytest

from base.BaseTestCase import BaseTestCase
from base.SessionPageFactory import SessionBundle
from login.page.model import AgentInfo

"""
全部楼盘P0用例 + 业务动作P0用例
"""


@allure.feature("全部楼盘P0用例检查")
class TestEstateManagerP0(BaseTestCase):

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-全部楼盘P0用例检查")
    def test_agent_estate_manager(self, pro_agent: SessionBundle) -> None:
        """
        经纪人楼盘P0用例检查
        :param agent_session:
        :return:
        """
        with allure.step("- 初始化页面对象"):
            loginPage = pro_agent.page  # 直接使用已登录的 page
            login = pro_agent.login
            estateMan = pro_agent.estateMan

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

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-全部楼盘P0用例检查")
    def test_zj_estate_manager(self, pro_zj: SessionBundle) -> None:
        """
        总监全部楼盘P0用例检查
        :param zj_session:
        :return:
        """
        with allure.step("- 初始化页面对象"):
            loginPage = pro_zj.page
            login = pro_zj.login
            homePage = pro_zj.homePage
            role = pro_zj.role
            estateMan = pro_zj.estateMan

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

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-业务动作P0用例")
    def test_shop_action_page(self, cust_shop: SessionBundle):
        """
        业务动作P0用例
        :param login:
        :param custEmployee:
        :return:
        """
        with allure.step("- 初始化页面对象"):
            loginPage = cust_shop.page
            login = cust_shop.login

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

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-动作管理P0用例")
    def test_zj_action_page(self, pro_zj: SessionBundle):
        """
        总监动作管理检查
        :param zj_session:
        :return:
        """
        with allure.step("- 初始化页面对象"):
            loginPage = pro_zj.page
            login = pro_zj.login
            homePage = pro_zj.homePage
            role = pro_zj.role

        with allure.step("- 检查丢盘述职"):
            homePage.manager_locator_home_page(loginPage, role)
            login.select_by_text(loginPage, "房源管理", False)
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

        # with allure.step("5.检查动作管理-上架记录"):
        #     login.select_by_text(loginPage, "上架记录")
        #     login.check_page(loginPage)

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
            login.select_by_text(loginPage, "空看管理")
            login.check_page(loginPage)
