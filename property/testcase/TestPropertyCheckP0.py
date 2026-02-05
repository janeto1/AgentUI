# -*- coding: utf-8 -*-
# @Time : 2025/9/2
# @Author : ruanyf1
import re

import allure
import pytest
from login.page.model import AgentInfo
from setting import HOME_ENV_URL

"""
房源P0用例
经纪人空间：
    功能菜单：上架房源、房源任务、二手房源、租赁房源、我的房源、部门房源、全部房源、二手列表跟进、租赁列表跟进、二手房源详情、租赁房源详情、房源详情跟进
    角色：经纪人

管理后台：
    功能菜单：房源列表：二手房源、租赁房源、二手房源列表跟进、租赁房源列表跟进、买卖房源详情、租赁房源详情、动作管理（跟进管理、带看管理）
    角色：总监
"""


@allure.feature("房源P0用例检查")
class TestPropertyCheckP0:

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-二手房源列表P0用例")
    def test_agent_property_search(self,
                                   login,
                                   proSearch,
                                   proDetail,
                                   proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param login:
        :param proSearch:
        :param proDetail:
        :param proEmployee:
        :return:
        """
        with allure.step("1.检查上架房源"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, HOME_ENV_URL)
            login.select_by_text(loginPage, "房源管理")
            login.select_by_role(loginPage, "menuitem", "上架房源")
            login.check_page(loginPage)

        with allure.step("2.检查房源任务"):
            login.select_by_text(loginPage, "房源任务 NEW")
            login.select_by_role(loginPage, "menuitem", "任务跟踪")
            login.check_page(loginPage)

        with allure.step("3.检查房源任务-买卖"):
            login.select_by_role(loginPage, "tab", "买卖")
            login.check_page(loginPage)

        with allure.step("4.检查房源任务-出租"):
            login.select_by_role(loginPage, "tab", "租赁")
            login.check_page(loginPage)

        with allure.step("5.检查房源任务-开发"):
            login.select_by_role(loginPage, "tab", "开发")
            login.check_page(loginPage)

        with allure.step("6.检查二手-我的房源"):
            login.select_by_text(loginPage, "房源管理")
            login.check_page(loginPage)

        with allure.step("7.检查二手-我的房源-列表跟进-拨打跟进"):
            proSearch.property_search_follow()

        with allure.step("8.检查二手-部门房源"):
            proSearch.select_property_list(0, "部门房源")
            login.check_page(loginPage)

        with allure.step("9.检查二手-全部房源"):
            proSearch.select_property_list(0, "全部房源")
            login.check_page(loginPage)

        with allure.step("10.检查二手-共享池"):
            proSearch.select_property_list(0, "共享池")
            login.check_page(loginPage)

        with allure.step("11.检查租赁-我的房源"):
            login.select_by_text(loginPage, "租赁房源")
            proSearch.select_property_list(1, "我的房源")
            login.check_page(loginPage)

        with allure.step("12.检查租赁-我的房源-列表跟进-拨打跟进"):
            phoneNum = proSearch.property_search_follow()
            assert re.fullmatch(r'\d+', phoneNum.strip()), f"返回的电话号码不是连续的数字: {phoneNum}"

        with allure.step("13.检查租赁-部门房源"):
            proSearch.select_property_list(1, "部门房源")
            login.check_page(loginPage)

        with allure.step("14.检查租赁-全部房源"):
            proSearch.select_property_list(1, "全部房源")
            login.check_page(loginPage)

        with allure.step("15.检查租赁-共享池"):
            proSearch.select_property_list(1, "共享池")
            login.check_page(loginPage)

        login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-二手房源详情P0用例")
    def test_shop_ershou_property_detail(self,
                                         login,
                                         proSearch,
                                         proDetail,
                                         proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param login:
        :param proSearch:
        :param proDetail:
        :param proEmployee:
        :return:
        """
        with allure.step("1.检查二手-选择我的房源第一套房源"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, HOME_ENV_URL)
            login.select_by_text(loginPage, "房源管理")
            proDetailPage = proSearch.choice_first_property()
            login.check_page(proDetailPage)

        with allure.step("2.检查二手-我的房源详情TAB-维护记录-跟进记录"):
            login.select_by_role(proDetailPage, "tab", "维护记录")
            login.check_page(proDetailPage)

        with allure.step("3.检查二手-我的房源详情TAB-维护记录-拜访"):
            login.select_by_role(proDetailPage, "radio", "拜访")
            login.check_page(proDetailPage)

        with allure.step("4.检查二手-我的房源详情TAB-维护记录-带看"):
            login.select_by_role(proDetailPage, "radio", "带看")
            login.check_page(proDetailPage)

        with allure.step("5.检查二手-我的房源详情TAB-维护记录-委托"):
            login.select_by_role(proDetailPage, "radio", "委托")
            login.check_page(proDetailPage)

        with allure.step("6.检查二手-我的房源详情TAB-维护记录-意向"):
            login.select_by_role(proDetailPage, "radio", "意向")
            login.check_page(proDetailPage)

        with allure.step("7.检查二手-我的房源详情TAB-维护记录-操作日志"):
            login.select_by_role(proDetailPage, "radio", "操作日志")
            login.check_page(proDetailPage)

        with allure.step("8.检查二手-我的房源详情TAB-权益人"):
            login.select_by_role(proDetailPage, "tab", "权益人")
            login.check_page(proDetailPage)

        with allure.step("9.检查二手-我的房源详情TAB-照片及VR"):
            login.select_by_role(proDetailPage, "tab", "照片及VR")
            login.check_page(proDetailPage)

        with allure.step("10.检查二手-我的房源详情TAB-楼盘信息"):
            login.select_by_role(proDetailPage, "tab", "楼盘信息")
            login.check_page(proDetailPage)

        with allure.step("11.检查二手-我的房源详情TAB-发布信息"):
            login.select_by_role(proDetailPage, "tab", "发布信息")
            login.check_page(proDetailPage)

        with allure.step("12.检查二手-我的房源详情TAB-推荐客源"):
            login.select_by_role(proDetailPage, "tab", "推荐客源")
            login.check_page(proDetailPage)

        with allure.step("13.检查二手-我的房源详情TAB-成交信息"):
            login.select_by_role(proDetailPage, "tab", "成交信息")
            login.check_page(proDetailPage)

        with allure.step("14.检查二手-我的房源详情TAB-任务跟踪"):
            login.select_by_role(proDetailPage, "tab", "任务跟踪")
            login.check_page(proDetailPage)

        with allure.step("15.检查二手-我的房源详情-房源维护"):
            login.select_by_text(proDetailPage, "房源维护")
            login.check_page(proDetailPage)

        with allure.step("16.检查二手-我的房源详情-理盘"):
            login.select_by_text(proDetailPage, "理盘")
            login.check_page(proDetailPage)

        with allure.step("17.检查二手-我的房源详情-发任务"):
            login.select_by_text(proDetailPage, "发任务")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("18.检查二手-我的房源详情-维护度"):
            maintancePage = login.open_newpage_by_text(proDetailPage, "维护度")
            login.check_page(maintancePage)
            login.close_page(maintancePage)

        with allure.step("19.检查二手-我的房源详情-房源分"):
            login.select_by_text(proDetailPage, "房源分")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("20.检查二手-房源详情-拨打跟进"):
            phoneNum = proDetail.properyty_detail_follow(proDetailPage)
            assert re.fullmatch(r'\d+', phoneNum.strip()), f"返回的电话号码不是连续的数字: {phoneNum}"

        with allure.step("21.检查二手-我的房源详情-下一套"):
            login.select_by_text(proDetailPage, "下一套")
            login.check_page(proDetailPage)

        with allure.step("22.检查二手-我的房源详情-上一套"):
            login.select_by_text(proDetailPage, "上一套")
            login.check_page(proDetailPage)

        with allure.step("23.清理数据"):
            login.close_page(proDetailPage)
            login.logout_agent(proEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-租赁房源详情P0用例")
    def test_shop_rent_property_detail(self,
                                       login,
                                       proSearch,
                                       proDetail,
                                       proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param login:
        :param proSearch:
        :param proDetail:
        :param proEmployee:
        :return:
        """
        with allure.step("1.检查租赁-选择我的房源第一套房源"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, HOME_ENV_URL)
            login.select_by_text(loginPage, "房源管理")
            login.wait_for_page(loginPage, timeout=1000)
            login.select_by_text(loginPage, "租赁房源")
            proSearch.select_rent_property_list(loginPage, 1, "我的房源")
            proDetailPage = proSearch.choice_first_property()
            login.check_page(proDetailPage)

        with allure.step("2.检查租赁-我的房源详情TAB-维护记录-跟进"):
            login.select_by_role(proDetailPage, "tab", "维护记录")
            login.check_page(proDetailPage)

        with allure.step("3.检查租赁-我的房源详情TAB-维护记录-带看"):
            login.select_by_role(proDetailPage, "radio", "带看")
            login.check_page(proDetailPage)

        with allure.step("4.检查租赁-我的房源详情TAB-维护记录-委托"):
            login.select_by_role(proDetailPage, "radio", "委托")
            login.check_page(proDetailPage)

        with allure.step("5.检查租赁-我的房源详情TAB-维护记录-操作日志"):
            login.select_by_role(proDetailPage, "radio", "操作日志")
            login.check_page(proDetailPage)

        with allure.step("6.检查租赁-我的房源详情TAB-权益人"):
            login.select_by_role(proDetailPage, "tab", "权益人")
            login.check_page(proDetailPage)

        with allure.step("7.检查租赁-我的房源详情TAB-照片及VR"):
            login.select_by_role(proDetailPage, "tab", "照片及VR")
            login.check_page(proDetailPage)

        with allure.step("8.检查租赁-我的房源详情TAB-楼盘信息"):
            login.select_by_role(proDetailPage, "tab", "楼盘信息")
            login.check_page(proDetailPage)

        with allure.step("9.检查租赁-我的房源详情TAB-发布信息"):
            login.select_by_role(proDetailPage, "tab", "发布信息")
            login.check_page(proDetailPage)

        with allure.step("10.检查租赁-我的房源详情TAB-推荐客源"):
            login.select_by_role(proDetailPage, "tab", "推荐客源")
            login.check_page(proDetailPage)

        with allure.step("11.检查租赁-我的房源详情TAB-成交信息"):
            login.select_by_role(proDetailPage, "tab", "成交信息")
            login.check_page(proDetailPage)

        with allure.step("12.检查租赁-我的房源详情TAB-任务跟踪"):
            login.select_by_role(proDetailPage, "tab", "任务跟踪")
            login.check_page(proDetailPage)

        with allure.step("13.检查租赁-我的房源详情-房源维护"):
            login.select_by_text(proDetailPage, "房源维护")
            login.check_page(proDetailPage)

        with allure.step("14.检查二手-我的房源详情-发任务"):
            login.select_by_text(proDetailPage, "发任务")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("15.检查二手-我的房源详情-房源分"):
            login.select_by_text(proDetailPage, "房源分")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("16.检查租赁-房源详情-拨打跟进"):
            phoneNum = proDetail.properyty_detail_follow(proDetailPage)
            assert re.fullmatch(r'\d+', phoneNum.strip()), f"返回的电话号码不是连续的数字: {phoneNum}"

        with allure.step("17.检查租赁-我的房源详情-下一套"):
            login.select_by_text(proDetailPage, "下一套")
            login.check_page(proDetailPage)

        with allure.step("18.检查租赁-我的房源详情-上一套"):
            login.select_by_text(proDetailPage, "上一套")
            login.check_page(proDetailPage)

        with allure.step("19.清理数据"):
            login.close_page(proDetailPage)
            login.logout_agent(proEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-二手房源列表P0用例")
    def test_zj_property_search(self,
                                login,
                                proSearch,
                                proDetail,
                                proEmployee: AgentInfo):
        """
        总监二手房源P0用例检查
        :param login:
        :param proSearch:
        :param proDetail:
        :param proEmployee:
        :return:
        """
        with allure.step("1.检查二手房源列表"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, HOME_ENV_URL)
            login.select_by_text(loginPage, "房源管理")
            login.select_by_role(loginPage, "menuitem", "房源列表")
            login.check_page(loginPage)

        with allure.step("2.检查二手房源列表-列表跟进-拨打跟进"):
            proSearch.property_search_follow_manager()

        with allure.step("3.检查租赁房源列表"):
            proSearch.select_by_text(loginPage, "租赁房源")
            login.check_page(loginPage)

        with allure.step("4.检查租赁房源列表-列表跟进-拨打跟进"):
            proSearch.property_search_follow_manager()

        with allure.step("5.检查动作管理-跟进管理-房源跟进"):
            login.select_by_text(loginPage, "动作管理")
            login.select_by_text(loginPage, "跟进管理")
            login.check_page(loginPage)

        with allure.step("6.检查动作管理-跟进管理-客源跟进"):
            login.select_by_text(loginPage, "客源跟进")
            login.check_page(loginPage)

        with allure.step("7.检查动作管理-带看管理"):
            login.select_by_text(loginPage, "带看管理")

        login.logout_manager(proEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-二手房源详情P0用例")
    def test_zj_ershou_property_detail(self,
                                       login,
                                       proSearch,
                                       proDetail,
                                       proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param login:
        :param proSearch:
        :param proDetail:
        :param proEmployee:
        :return:
        """
        with allure.step("1.检查二手-选择我的房源第一套房源"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, HOME_ENV_URL)
            login.select_by_text(loginPage, "房源管理")
            login.select_by_role(loginPage, "menuitem", "房源列表")
            proSearch.select_sale_property_list(loginPage)
            proDetailPage = proSearch.choice_first_property()
            login.check_page(proDetailPage)

        with allure.step("2.检查二手-我的房源详情TAB-维护记录-拜访"):
            login.select_by_role(proDetailPage, "radio", "拜访")
            login.check_page(proDetailPage)

        with allure.step("3.检查二手-我的房源详情TAB-维护记录-带看"):
            login.select_by_role(proDetailPage, "radio", "带看")
            login.check_page(proDetailPage)

        with allure.step("4.检查二手-我的房源详情TAB-维护记录-委托"):
            login.select_by_role(proDetailPage, "radio", "委托")
            login.check_page(proDetailPage)

        with allure.step("5.检查二手-我的房源详情TAB-维护记录-意向"):
            login.select_by_role(proDetailPage, "radio", "意向")
            login.check_page(proDetailPage)

        with allure.step("6.检查二手-我的房源详情TAB-维护记录-操作日志"):
            login.select_by_role(proDetailPage, "radio", "操作日志")
            login.check_page(proDetailPage)

        with allure.step("7.检查二手-我的房源详情TAB-维护记录-跟进"):
            login.select_by_role(proDetailPage, "radio", "跟进")
            login.check_page(proDetailPage)

        with allure.step("8.检查二手-我的房源详情TAB-房源信息"):
            login.select_by_role(proDetailPage, "tab", "房源信息")
            login.check_page(proDetailPage)

        with allure.step("9.检查二手-我的房源详情TAB-权益人"):
            login.select_by_role(proDetailPage, "tab", "权益人")
            login.check_page(proDetailPage)

        with allure.step("10.检查二手-我的房源详情TAB-照片及VR"):
            login.select_by_role(proDetailPage, "tab", "照片及VR")
            login.check_page(proDetailPage)

        with allure.step("11.检查二手-我的房源详情TAB-楼盘信息"):
            login.select_by_role(proDetailPage, "tab", "楼盘信息")
            login.check_page(proDetailPage)

        with allure.step("12.检查二手-我的房源详情TAB-发布信息"):
            login.select_by_role(proDetailPage, "tab", "发布信息")
            login.check_page(proDetailPage)

        with allure.step("13.检查二手-我的房源详情TAB-推荐客源"):
            login.select_by_role(proDetailPage, "tab", "推荐客源")
            login.check_page(proDetailPage)

        with allure.step("14.检查二手-我的房源详情TAB-成交信息"):
            login.select_by_role(proDetailPage, "tab", "成交信息")
            login.check_page(proDetailPage)

        with allure.step("15.检查二手-我的房源详情TAB-任务跟踪"):
            login.select_by_role(proDetailPage, "tab", "任务跟踪")
            login.check_page(proDetailPage)

        with allure.step("16.检查二手-我的房源详情-维护度"):
            maintancePage = login.open_newpage_by_text(proDetailPage, "维护度")
            login.check_page(maintancePage)
            login.close_page(maintancePage)

        with allure.step("17.检查二手-我的房源详情-房源分"):
            login.select_by_text(proDetailPage, "房源分")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("18.检查二手-我的房源详情-房源维护"):
            login.select_by_text(proDetailPage, "房源维护")
            login.check_page(proDetailPage)

        with allure.step("19.检查二手-我的房源详情-理盘"):
            login.select_by_text(proDetailPage, "理盘")
            login.check_page(proDetailPage)

        with allure.step("20.检查二手-我的房源详情-发任务"):
            login.select_by_text(proDetailPage, "发任务")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("21.检查二手-房源详情-拨打跟进"):
            phoneNum = proDetail.manager_properyty_detail_follow(proDetailPage)
            assert re.fullmatch(r'\d+', phoneNum.strip()), f"返回的电话号码不是连续的数字: {phoneNum}"

        with allure.step("22.检查二手-我的房源详情-下一套"):
            login.select_by_text(proDetailPage, "下一套")
            login.check_page(proDetailPage)

        with allure.step("23.检查二手-我的房源详情-上一套"):
            login.select_by_text(proDetailPage, "上一套")
            login.check_page(proDetailPage)

        with allure.step("24.清理数据"):
            login.close_page(proDetailPage)
            login.logout_manager(proEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-租赁房源详情P0用例")
    def test_zj_rent_property_detail(self,
                                     login,
                                     proSearch,
                                     proDetail,
                                     proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param login:
        :param proSearch:
        :param proDetail:
        :param proEmployee:
        :return:
        """
        with allure.step("1.检查租赁-选择我的房源第一套房源"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, HOME_ENV_URL)
            login.select_by_text(loginPage, "房源管理")
            login.select_by_role(loginPage, "menuitem", "房源列表")
            proSearch.select_rent_property_list(loginPage, 0, "租赁房源")
            login.wait_for_page(loginPage, timeout=1000)
            proDetailPage = proSearch.choice_first_property()
            login.check_page(proDetailPage)

        with allure.step("2.检查租赁-我的房源详情TAB-维护记录-带看"):
            login.select_by_role(proDetailPage, "radio", "带看")
            login.check_page(proDetailPage)

        with allure.step("3.检查租赁-我的房源详情TAB-维护记录-委托"):
            login.select_by_role(proDetailPage, "radio", "委托")
            login.check_page(proDetailPage)

        with allure.step("4.检查租赁-我的房源详情TAB-维护记录-操作日志"):
            login.select_by_role(proDetailPage, "radio", "操作日志")
            login.check_page(proDetailPage)

        with allure.step("5.检查租赁-我的房源详情TAB-维护记录-跟进"):
            login.select_by_role(proDetailPage, "radio", "跟进")
            login.check_page(proDetailPage)

        with allure.step("6.检查租赁-我的房源详情TAB-房源信息"):
            login.select_by_role(proDetailPage, "tab", "房源信息")
            login.check_page(proDetailPage)

        with allure.step("7.检查租赁-我的房源详情TAB-权益人"):
            login.select_by_role(proDetailPage, "tab", "权益人")
            login.check_page(proDetailPage)

        with allure.step("8.检查租赁-我的房源详情TAB-照片及VR"):
            login.select_by_role(proDetailPage, "tab", "照片及VR")
            login.check_page(proDetailPage)

        with allure.step("9.检查租赁-我的房源详情TAB-楼盘信息"):
            login.select_by_role(proDetailPage, "tab", "楼盘信息")
            login.check_page(proDetailPage)

        with allure.step("10.检查租赁-我的房源详情TAB-发布信息"):
            login.select_by_role(proDetailPage, "tab", "发布信息")
            login.check_page(proDetailPage)

        with allure.step("11.检查租赁-我的房源详情TAB-推荐客源"):
            login.select_by_role(proDetailPage, "tab", "推荐客源")
            login.check_page(proDetailPage)

        with allure.step("12.检查租赁-我的房源详情TAB-成交信息"):
            login.select_by_role(proDetailPage, "tab", "成交信息")
            login.check_page(proDetailPage)

        with allure.step("13.检查租赁-我的房源详情TAB-任务跟踪"):
            login.select_by_role(proDetailPage, "tab", "任务跟踪")
            login.check_page(proDetailPage)

        with allure.step("14.检查租赁-我的房源详情-房源分"):
            login.select_by_text(proDetailPage, "房源分")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("15.检查租赁-我的房源详情-房源维护"):
            login.select_by_text(proDetailPage, "房源维护")
            login.check_page(proDetailPage)

        with allure.step("16.检查租赁-我的房源详情-发任务"):
            login.select_by_text(proDetailPage, "发任务")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("17.检查租赁-房源详情-拨打跟进"):
            phoneNum = proDetail.manager_properyty_detail_follow(proDetailPage)
            assert re.fullmatch(r'\d+', phoneNum.strip()), f"返回的电话号码不是连续的数字: {phoneNum}"

        with allure.step("18.检查租赁-我的房源详情-下一套"):
            login.select_by_text(proDetailPage, "下一套")
            login.check_page(proDetailPage)

        with allure.step("19.检查租赁-我的房源详情-上一套"):
            login.select_by_text(proDetailPage, "上一套")
            login.check_page(proDetailPage)

        with allure.step("20.清理数据"):
            login.close_page(proDetailPage)
            login.logout_manager(proEmployee.zjName, loginPage)
