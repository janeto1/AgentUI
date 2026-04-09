# -*- coding: utf-8 -*-
# @Time : 2025/9/8
# @Author : ruanyf1
import allure
import pytest

from base.BaseTestCase import BaseTestCase
from base.SessionPageFactory import SessionBundle
from conftest import homePage
from login.page.model import AgentInfo
import re

"""
客源P0用例检查
经纪人空间：
    功能菜单：录入客源、我的私客、组别公客、商圈公客、官网用户、列表跟进、我的私客详情、客源详情跟进
    角色：经纪人、店长
管理后台：
    功能菜单：客源列表、列表跟进、客源详情、客源详情跟进
    角色：总监
"""


@allure.feature("客源P0用例检查")
class TestCustomerCheckP0(BaseTestCase):

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-客源列表P0用例")
    def test_agent_customer_search(self, cust_agent: SessionBundle):
        """
        检查客源搜索
        :param cust_agent:
        :return:
        """
        with allure.step("- 初始化页面对象"):
            loginPage = cust_agent.page
            self.register_popup_cleanup(loginPage)
            login = cust_agent.login
            custSearch = cust_agent.custSearch

        with allure.step("- 检查录入客源"):
            login.select_by_text(loginPage, "客源管理")
            login.select_by_role(loginPage, "menuitem", "录入客户")
            login.check_page(loginPage)

        with allure.step("- 检查我的私客"):
            login.select_by_role(loginPage, "menuitem", "我的私客")
            login.check_page(loginPage)

        with allure.step("- 检查我的私客列表跟进-拨打跟进"):
            phoneNum = custSearch.customer_search_follow()
            # 验证返回的电话号码是连续的数字
            assert re.search(r'\d{7,15}', phoneNum.strip()), f"电话号码格式无效: {phoneNum}"

        with allure.step("- 检查组别公客"):
            login.select_by_role(loginPage, "menuitem", "组别公客")
            login.check_page(loginPage)

        with allure.step("- 检查商圈公客"):
            login.select_by_role(loginPage, "menuitem", "商圈公客")
            login.check_page(loginPage)

        with allure.step("- 检查官网用户"):
            login.select_by_role(loginPage, "menuitem", "官网用户")
            login.check_page(loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-客源详情P0用例")
    def test_shop_customer_detail(self, cust_shop: SessionBundle):
        """
        客源详情P0用例
        :param cust_shop:
        :return:
        """
        with allure.step("- 初始化页面对象"):
            loginPage = cust_shop.page
            login = cust_shop.login
            custSearch = cust_shop.custSearch
            custDetail = cust_shop.custDetail

        with allure.step("- 登录打开客源详情页面"):
            login.select_by_text(loginPage, "客源管理")
            login.select_by_role(loginPage, "menuitem", "我的私客")
            customerDetail = custSearch.search_customer_byType(loginPage, "agent")
            self.register_page_cleanup(customerDetail)
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-跟进记录"):
            login.select_by_role(customerDetail, "tab", "跟进记录")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-配房单"):
            login.select_by_role(customerDetail, "tab", "配房单")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-带看记录"):
            login.select_by_role(customerDetail, "tab", "带看记录")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-意向记录"):
            tradeType = custDetail.which_type_for_customer(customerDetail)
            if tradeType == "求购":
                login.select_by_role(customerDetail, "tab", "意向记录")
                login.check_page(customerDetail)
            else:
                pass

        with allure.step("- 检查客源详情TAB-交易记录"):
            login.select_by_role(customerDetail, "tab", "交易记录")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-客户需求"):
            login.select_by_role(customerDetail, "tab", "客户需求")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-推荐房源"):
            login.select_by_role(customerDetail, "tab", "推荐房源")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-名下房产"):
            login.select_by_role(customerDetail, "tab", "名下房产")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-操作日志"):
            login.select_by_role(customerDetail, "tab", "操作日志")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情-客源跟进-拨打跟进"):
            phoneNum = custDetail.customer_detail_follow(customerDetail)
            assert re.search(r'\d{7,15}', phoneNum.strip()), f"电话号码格式无效: {phoneNum}"

        with allure.step("- 检查客源详情-下一页"):
            login.select_by_text(customerDetail, "下一页")
            login.check_page(customerDetail)

        with allure.step("- 翻页操作增加缓冲，避免操作太快"):
            customerDetail.wait_for_timeout(timeout=1000)

        with allure.step("- 检查客源详情-上一页"):
            login.select_by_text(customerDetail, "上一页")
            login.check_page(customerDetail)

        with allure.step("- 清理登录数据"):
            login.close_page(customerDetail)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-客源列表")
    def test_zj_customer_search(self, cust_zj: SessionBundle):
        """
        总监-客源列表P0用例
        :param cust_zj:
        """
        with allure.step("- 初始化页面对象"):
            loginPage = cust_zj.page
            homePage = cust_zj.homePage
            role = cust_zj.role
            login = cust_zj.login
            custSearch = cust_zj.custSearch
            self.register_popup_cleanup(loginPage)

        with allure.step("- 登录打开总监-客源列表页面"):
            homePage.manager_locator_home_page(homePage, role)
            login.select_by_text(loginPage, "客源管理")
            login.select_by_role(loginPage, "menuitem", "客源列表")
            login.check_page(loginPage)

        with allure.step("- 检查客源列表-拨打跟进"):
            phoneNum = custSearch.customer_search_follow()
            # 验证返回的电话号码是连续的数字
            assert re.search(r'\d{7,15}', phoneNum.strip()), f"电话号码格式无效: {phoneNum}"

        with allure.step("- 检查总监-客源列表页面-组别公客"):
            login.select_by_text(loginPage, "组别公客")
            login.check_page(loginPage)

        with allure.step("- 检查总监-客源列表页面-商圈公客"):
            login.select_by_text(loginPage, "商圈公客")
            login.check_page(loginPage)

        with allure.step("- 检查总监-客源列表页面-官网用户"):
            login.select_by_text(loginPage, "官网用户")
            login.check_page(loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-客源详情P0用例")
    def test_zj_customer_detail(self, cust_zj: SessionBundle):
        """
        客源详情P0用例
        :param cust_zj:
        :return:
        """
        with allure.step("- 初始化页面对象"):
            loginPage = cust_zj.page
            login = cust_zj.login
            homePage = cust_zj.homePage
            role = cust_zj.role
            custSearch = cust_zj.custSearch
            custDetail = cust_zj.custDetail

        with allure.step("- 登录打开客源详情页面"):
            homePage.manager_locator_home_page(homePage, role)
            kygl = login.is_element_visible("text=客源管理")
            if not kygl:
                login.select_by_text(loginPage, "客源管理")
            login.select_by_role(loginPage, "menuitem", "客源列表")
            login.select_by_role(loginPage, "tab", "客源列表")
            customerDetail = custSearch.search_customer_byType(loginPage, "manager")
            self.register_page_cleanup(customerDetail)
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-跟进记录"):
            login.select_by_role(customerDetail, "tab", "跟进记录")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-配房单"):
            login.select_by_role(customerDetail, "tab", "配房单")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-带看记录"):
            login.select_by_role(customerDetail, "tab", "带看记录")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-意向记录"):
            tradeType = custDetail.which_type_for_customer(customerDetail)
            if tradeType == "求购":
                login.select_by_role(customerDetail, "tab", "意向记录")
                login.check_page(customerDetail)
            else:
                pass

        with allure.step("- 检查客源详情TAB-推荐房源"):
            login.select_by_role(customerDetail, "tab", "智能推荐")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-名下房产"):
            login.select_by_role(customerDetail, "tab", "名下房产")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-交易记录"):
            login.select_by_role(customerDetail, "tab", "交易记录")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-客户需求"):
            login.select_by_role(customerDetail, "tab", "客户需求")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情TAB-操作日志"):
            login.select_by_role(customerDetail, "tab", "操作日志")
            login.check_page(customerDetail)

        with allure.step("- 检查客源详情-客源跟进-拨打跟进"):
            phoneNum = custDetail.customer_detail_follow(customerDetail)
            assert re.search(r'\d{7,15}', phoneNum.strip()), f"电话号码格式无效: {phoneNum}"

        with allure.step("- 检查客源详情-下一页"):
            login.select_by_text(customerDetail, "下一页")
            login.check_page(customerDetail)

        with allure.step("- 翻页操作增加缓冲，避免操作太快"):
            customerDetail.wait_for_timeout(timeout=1000)

        with allure.step("- 检查客源详情-上一页"):
            login.select_by_text(customerDetail, "上一页")
            login.check_page(customerDetail)

        with allure.step("- 清理登录数据"):
            login.close_page(customerDetail)
