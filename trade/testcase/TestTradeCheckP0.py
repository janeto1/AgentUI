# -*- coding: utf-8 -*-
# @Time : 2025/9/10
# @Author : ruanyf1
import allure
import pytest
from login.page.model import AgentInfo
from setting import HOME_ENV_URL

"""
交易P0用例
经纪人空间：
    功能菜单：二手交易、租赁交易、一手交易、意向管理、点评管理、二手交易详情、租赁交易详情
    角色：经纪人
"""


@allure.feature("交易P0用例检查")
class TestTradeCheckP0:

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-交易列表P0用例")
    @pytest.mark.run(order=1)
    def test_agent_trade_search(self,
                                login,
                                anyuan,
                                custEmployee: AgentInfo):
        """
        检查客源搜索
        :param login_page:
        :return:
        """
        with allure.step("1.检查列表-二手交易"):
            loginPage = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, HOME_ENV_URL)
            login.select_by_text(loginPage, "交易管理")
            login.select_by_role(loginPage, "menuitem", "二手交易")
            login.check_page(loginPage)

        with allure.step("2.检查列表-租赁交易"):
            login.select_by_role(loginPage, "menuitem", "租赁交易")
            login.check_page(loginPage)

        with allure.step("3.检查列表-一手交易"):
            login.select_by_role(loginPage, "menuitem", "一手交易")
            login.check_page(loginPage)

        with allure.step("4.检查列表-意向管理"):
            login.select_by_role(loginPage, "menuitem", "意向管理")
            login.check_page(loginPage)

        with allure.step("5.检查列表-点评管理"):
            login.select_by_role(loginPage, "menuitem", "点评管理")
            login.check_page(loginPage)

        with allure.step("6.清理数据"):
            login.logout_agent(custEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-二手交易详情P0用例")
    @pytest.mark.run(order=2)
    def test_shop_trade_detail(self,
                               login,
                               anyuan,
                               custEmployee: AgentInfo):
        """
        检查客源详情
        :param login_page:
        :return:
        """
        with allure.step("1.检查详情-二手交易"):
            loginPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, HOME_ENV_URL)
            login.close_popup(loginPage, "Close")
            login.close_duty_popup(loginPage)
            login.select_by_text(loginPage, "交易管理")
            login.select_by_role(loginPage, "menuitem", "二手交易")
            tradeDetail = anyuan.choice_first_trade(loginPage, "MT31")
            login.check_page(tradeDetail)

        with allure.step("2.检查二手交易详情TAB-解约信息"):
            login.select_by_text(tradeDetail, "解约信息")
            login.check_page(tradeDetail)

        with allure.step("3.检查二手交易详情TAB-诉讼信息"):
            login.select_by_text(tradeDetail, "诉讼信息")
            login.check_page(tradeDetail)

        with allure.step("4.检查二手交易详情TAB-业绩分成"):
            login.select_by_text(tradeDetail, "业绩分成")
            login.check_page(tradeDetail)

        with allure.step("5.检查二手交易详情TAB-投诉信息"):
            login.select_by_text(tradeDetail, "投诉信息")
            login.check_page(tradeDetail)

        with allure.step("6.检查二手交易详情TAB-缓发信息"):
            login.select_by_text(tradeDetail, "缓发信息")
            login.check_page(tradeDetail)

        with allure.step("7.检查二手交易详情TAB-风险信息"):
            login.select_by_text(tradeDetail, "风险信息")
            login.check_page(tradeDetail)

        with allure.step("8.检查二手交易详情TAB-环节负责人"):
            login.select_by_text(tradeDetail, "环节负责人")
            login.check_page(tradeDetail)

        with allure.step("9.检查二手交易详情TAB-日志信息"):
            login.select_by_text(tradeDetail, "日志信息")
            login.check_page(tradeDetail)

        with allure.step("10.检查二手交易详情TAB-材料信息"):
            login.select_by_text(tradeDetail, "材料信息")
            login.check_page(tradeDetail)

        with allure.step("11.检查二手交易详情TAB-代收代付"):
            login.select_by_text(tradeDetail, "代收代付")
            login.check_page(tradeDetail)

        with allure.step("12.检查二手交易详情TAB-收佣信息"):
            login.select_by_text(tradeDetail, "收佣信息")
            login.check_page(tradeDetail)

        with allure.step("13.清理数据"):
            login.close_page(tradeDetail)
            login.logout_agent(custEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-租赁交易详情P0用例")
    @pytest.mark.run(order=3)
    def test_shop_rent_trade_detail(self,
                                    login,
                                    anyuan,
                                    custEmployee: AgentInfo):
        """
        检查租赁交易详情
        :param login_page:
        :return:
        """

        with allure.step("1.检查详情-租赁交易"):
            loginPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, HOME_ENV_URL)
            login.close_popup(loginPage, "Close")
            login.close_duty_popup(loginPage)
            login.select_by_text(loginPage, "交易管理")
            login.select_by_role(loginPage, "menuitem", "租赁交易")
            tradeDetail = anyuan.choice_first_trade(loginPage, "ZT31")
            login.check_page(tradeDetail)

        with allure.step("2.检查二手交易详情TAB-解约信息"):
            login.select_by_text(tradeDetail, "解约信息")
            login.check_page(tradeDetail)

        with allure.step("3.检查二手交易详情TAB-诉讼信息"):
            login.select_by_text(tradeDetail, "诉讼信息")
            login.check_page(tradeDetail)

        with allure.step("4.检查二手交易详情TAB-业绩分成"):
            login.select_by_text(tradeDetail, "业绩分成")
            login.check_page(tradeDetail)

        with allure.step("5.检查二手交易详情TAB-投诉信息"):
            login.select_by_text(tradeDetail, "投诉信息")
            login.check_page(tradeDetail)

        with allure.step("6.检查二手交易详情TAB-缓发信息"):
            login.select_by_text(tradeDetail, "缓发信息")
            login.check_page(tradeDetail)

        with allure.step("7.检查二手交易详情TAB-风险信息"):
            login.select_by_text(tradeDetail, "风险信息")
            login.check_page(tradeDetail)

        with allure.step("8.检查二手交易详情TAB-环节负责人"):
            login.select_by_text(tradeDetail, "环节负责人")
            login.check_page(tradeDetail)

        with allure.step("9.检查二手交易详情TAB-日志信息"):
            login.select_by_text(tradeDetail, "日志信息")
            login.check_page(tradeDetail)

        with allure.step("10.检查二手交易详情TAB-材料信息"):
            login.select_by_text(tradeDetail, "材料信息")
            login.check_page(tradeDetail)

        with allure.step("11.检查二手交易详情TAB-代收代付"):
            login.select_by_text(tradeDetail, "代收代付")
            login.check_page(tradeDetail)

        with allure.step("12.检查二手交易详情TAB-收佣信息"):
            login.select_by_text(tradeDetail, "收佣信息")
            login.check_page(tradeDetail)

        with allure.step("13.清理数据"):
            login.close_page(tradeDetail)
            login.logout_agent(custEmployee.shopName, loginPage)
