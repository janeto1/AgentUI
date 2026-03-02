# -*- coding: utf-8 -*-
# @Time : 2025/9/8
# @Author : ruanyf1
import allure
import pytest
from login.page.model import AgentInfo
import re

"""
客源P0用例检查
经纪人空间：
    功能菜单：录入客源、我的私客、组别公客、商圈公客、官网用户、列表跟进、我的私客详情、客源详情跟进、业务动作：房源跟进、客源跟进、带看记录、人员盘点、丢盘述职
    角色：经纪人、店长
管理后台：
    功能菜单：客源列表、列表跟进、客源详情、客源详情跟进
    角色：总监
"""


@allure.feature("客源P0用例检查")
class TestCustomerCheckP0:

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-客源列表P0用例")
    def test_agent_customer_search(self,
                                   login,
                                   custSearch,
                                   custEmployee: AgentInfo):
        """
        检查客源搜索
        :param login_page:
        :return:
        """
        with allure.step("1.检查录入客源"):
            loginPage = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, custEmployee.agentRole)
            login.select_by_text(loginPage, "客源管理")
            login.select_by_role(loginPage, "menuitem", "录入客户")
            login.check_page(loginPage)

        with allure.step("2.检查我的私客"):
            login.select_by_role(loginPage, "menuitem", "我的私客")
            login.check_page(loginPage)

        with allure.step("3.检查我的私客列表跟进-拨打跟进"):
            phoneNum = custSearch.customer_search_follow()
            # 验证返回的电话号码是连续的数字
            assert re.search(r'\d{7,15}', phoneNum.strip()), f"电话号码格式无效: {phoneNum}"

        with allure.step("4.检查组别公客"):
            login.select_by_role(loginPage, "menuitem", "组别公客")
            login.check_page(loginPage)

        with allure.step("5.检查商圈公客"):
            login.select_by_role(loginPage, "menuitem", "商圈公客")
            login.check_page(loginPage)

        with allure.step("6.检查官网用户"):
            login.select_by_role(loginPage, "menuitem", "官网用户")
            login.check_page(loginPage)

        with allure.step("7.清理登录数据"):
            login.logout_agent(custEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-客源详情P0用例")
    def test_shop_customer_detail(self,
                                  login,
                                  custSearch,
                                  custDetail,
                                  custEmployee: AgentInfo):
        """
        客源详情P0用例
        :param login:
        :param custSearch:
        :param custEmployee:
        :return:
        """

        with allure.step("1.登录打开客源详情页面"):
            loginPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, custEmployee.shopRole)
            login.select_by_text(loginPage, "客源管理")
            customerDetail = custSearch.search_customer_byType(loginPage, "agent")
            login.check_page(customerDetail)

        with allure.step("2.检查客源详情TAB-跟进记录"):
            login.select_by_role(customerDetail, "tab", "跟进记录")
            login.check_page(customerDetail)

        with allure.step("3.检查客源详情TAB-配房单"):
            login.select_by_role(customerDetail, "tab", "配房单")
            login.check_page(customerDetail)

        with allure.step("4.检查客源详情TAB-带看记录"):
            login.select_by_role(customerDetail, "tab", "带看记录")
            login.check_page(customerDetail)

        with allure.step("5.检查客源详情TAB-意向记录"):
            tradeType = custDetail.which_type_for_customer(customerDetail)
            if tradeType == "求购":
                login.select_by_role(customerDetail, "tab", "意向记录")
                login.check_page(customerDetail)
            else:
                pass

        with allure.step("6.检查客源详情TAB-交易记录"):
            login.select_by_role(customerDetail, "tab", "交易记录")
            login.check_page(customerDetail)

        with allure.step("7.检查客源详情TAB-客户需求"):
            login.select_by_role(customerDetail, "tab", "客户需求")
            login.check_page(customerDetail)

        with allure.step("8.检查客源详情TAB-推荐房源"):
            login.select_by_role(customerDetail, "tab", "推荐房源")
            login.check_page(customerDetail)

        with allure.step("9.检查客源详情TAB-名下房产"):
            login.select_by_role(customerDetail, "tab", "名下房产")
            login.check_page(customerDetail)

        with allure.step("10.检查客源详情TAB-操作日志"):
            login.select_by_role(customerDetail, "tab", "操作日志")
            login.check_page(customerDetail)

        with allure.step("11.检查客源详情-客源跟进-拨打跟进"):
            phoneNum = custDetail.customer_detail_follow(customerDetail)
            assert re.search(r'\d{7,15}', phoneNum.strip()), f"电话号码格式无效: {phoneNum}"

        with allure.step("12.检查客源详情-下一页"):
            login.select_by_text(customerDetail, "下一页")
            login.check_page(customerDetail)

        with allure.step("13.翻页操作增加缓冲，避免操作太快"):
            customerDetail.wait_for_timeout(timeout=1000)

        with allure.step("14.检查客源详情-上一页"):
            login.select_by_text(customerDetail, "上一页")
            login.check_page(customerDetail)

        with allure.step("15.清理登录数据"):
            login.close_page(customerDetail)
            login.logout_agent(custEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-业务动作P0用例")
    def test_agent_action_page(self,
                               login,
                               custEmployee: AgentInfo):
        """
        业务动作P0用例
        :param login:
        :param custEmployee:
        :return:
        """
        with allure.step("1.业务动作-房源跟进"):
            loginPage = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, custEmployee.agentRole)
            login.select_by_text(loginPage, "业务动作")
            login.check_page(loginPage)

        with allure.step("2.业务动作-客源跟进"):
            login.select_by_role(loginPage, "menuitem", "客源跟进")
            login.check_page(loginPage)

        with allure.step("3.业务动作-带看记录"):
            login.select_by_role(loginPage, "menuitem", "带看记录")
            login.check_page(loginPage)

        with allure.step("4.业务动作-人员盘点"):
            login.select_by_role(loginPage, "menuitem", "人员盘点")
            login.check_page(loginPage)

        with allure.step("5.业务动作-丢盘述职"):
            login.select_by_role(loginPage, "menuitem", "丢盘述职")
            login.check_page(loginPage)

        login.logout_agent(custEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-客源列表")
    def test_zj_customer_search(self,
                                login,
                                custSearch,
                                custEmployee: AgentInfo):
        """
        总监-客源列表P0用例
        :param login:
        :param custEmployee:
        """
        with allure.step("1.登录打开总监-客源列表页面"):
            loginPage = login.agent_login(custEmployee.zjAcct, custEmployee.zjPwd, custEmployee.zjRole)
            login.select_by_text(loginPage, "客源管理")
            login.select_by_role(loginPage, "menuitem", "客源列表")
            login.check_page(loginPage)

        with allure.step("2.检查客源列表-拨打跟进"):
            phoneNum = custSearch.customer_search_follow()
            # 验证返回的电话号码是连续的数字
            assert re.search(r'\d{7,15}', phoneNum.strip()), f"电话号码格式无效: {phoneNum}"

        with allure.step("3.检查总监-客源列表页面-组别公客"):
            login.select_by_text(loginPage, "组别公客")
            login.check_page(loginPage)

        with allure.step("4.检查总监-客源列表页面-商圈公客"):
            login.select_by_text(loginPage, "商圈公客")
            login.check_page(loginPage)

        with allure.step("5.检查总监-客源列表页面-官网用户"):
            login.select_by_text(loginPage, "官网用户")
            login.check_page(loginPage)

        with allure.step("6.清理登录数据"):
            login.logout_manager(custEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-客源详情P0用例")
    def test_zj_customer_detail(self,
                                login,
                                custSearch,
                                custDetail,
                                custEmployee: AgentInfo):
        """
        客源详情P0用例
        :param login:
        :param custSearch:
        :param custEmployee:
        :return:
        """

        with allure.step("1.登录打开客源详情页面"):
            loginPage = login.agent_login(custEmployee.zjAcct, custEmployee.zjPwd, custEmployee.zjRole)
            login.select_by_text(loginPage, "客源管理")
            login.select_by_role(loginPage, "menuitem", "客源列表")
            customerDetail = custSearch.search_customer_byType(loginPage, "manager")
            login.check_page(customerDetail)

        with allure.step("2.检查客源详情TAB-跟进记录"):
            login.select_by_role(customerDetail, "tab", "跟进记录")
            login.check_page(customerDetail)

        with allure.step("3.检查客源详情TAB-配房单"):
            login.select_by_role(customerDetail, "tab", "配房单")
            login.check_page(customerDetail)

        with allure.step("4.检查客源详情TAB-带看记录"):
            login.select_by_role(customerDetail, "tab", "带看记录")
            login.check_page(customerDetail)

        with allure.step("5.检查客源详情TAB-意向记录"):
            tradeType = custDetail.which_type_for_customer(customerDetail)
            if tradeType == "求购":
                login.select_by_role(customerDetail, "tab", "意向记录")
                login.check_page(customerDetail)
            else:
                pass

        with allure.step("6.检查客源详情TAB-推荐房源"):
            login.select_by_role(customerDetail, "tab", "智能推荐")
            login.check_page(customerDetail)

        with allure.step("7.检查客源详情TAB-名下房产"):
            login.select_by_role(customerDetail, "tab", "名下房产")
            login.check_page(customerDetail)

        with allure.step("8.检查客源详情TAB-交易记录"):
            login.select_by_role(customerDetail, "tab", "交易记录")
            login.check_page(customerDetail)

        with allure.step("9.检查客源详情TAB-客户需求"):
            login.select_by_role(customerDetail, "tab", "客户需求")
            login.check_page(customerDetail)

        with allure.step("10.检查客源详情TAB-操作日志"):
            login.select_by_role(customerDetail, "tab", "操作日志")
            login.check_page(customerDetail)

        with allure.step("11.检查客源详情-客源跟进-拨打跟进"):
            phoneNum = custDetail.customer_detail_follow(customerDetail)
            assert re.search(r'\d{7,15}', phoneNum.strip()), f"电话号码格式无效: {phoneNum}"

        with allure.step("12.检查客源详情-下一页"):
            login.select_by_text(customerDetail, "下一页")
            login.check_page(customerDetail)

        with allure.step("13.翻页操作增加缓冲，避免操作太快"):
            customerDetail.wait_for_timeout(timeout=1000)

        with allure.step("14.检查客源详情-上一页"):
            login.select_by_text(customerDetail, "上一页")
            login.check_page(customerDetail)

        with allure.step("15.清理登录数据"):
            login.close_page(customerDetail)
            login.logout_manager(custEmployee.zjName, loginPage)
