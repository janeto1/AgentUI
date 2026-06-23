# -*- coding: utf-8 -*-
# @Time : 2025/9/10
# @Author : ruanyf1
import allure
import pytest

from base.BaseTestCase import BaseTestCase
from login.page.model import AgentInfo

"""
交易P0用例
经纪人空间：
    功能菜单：二手交易、租赁交易、一手交易、意向管理、点评管理、二手交易详情、租赁交易详情
    角色：经纪人
"""


@allure.feature("交易P0用例检查")
class TestTradeCheckP0(BaseTestCase):

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-交易列表P0用例")
    def test_shop_trade_search(self, login, custEmployee: AgentInfo):
        """
        检查客源搜索
        :param cust_shop:
        :return:
        """
        with allure.step("- 店长登录"):
            loginPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, custEmployee.shopRole)
            self.register_logout_cleanup(login, loginPage, custEmployee.shopName, custEmployee.shopRole)

        with allure.step("- 检查列表-二手交易"):
            login.select_by_text(loginPage, "交易管理")
            login.select_by_role(loginPage, "menuitem", "二手交易")
            login.check_page(loginPage)

        with allure.step("- 检查列表-租赁交易"):
            login.select_by_role(loginPage, "menuitem", "租赁交易")
            login.check_page(loginPage)

        with allure.step("- 检查列表-一手交易"):
            login.select_by_role(loginPage, "menuitem", "一手交易")
            login.check_page(loginPage)

        with allure.step("- 检查列表-意向管理"):
            login.select_by_role(loginPage, "menuitem", "意向管理")
            login.check_page(loginPage)

        with allure.step("- 检查列表-点评管理"):
            login.select_by_role(loginPage, "menuitem", "点评管理")
            login.check_page(loginPage)

        with allure.step("- 检查列表-任务分配"):
            login.select_by_role(loginPage, "menuitem", "任务分配")
            login.check_page(loginPage)

        with allure.step("- 店长登出"):
            login.logout_agent(custEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-案源详情居间环节查看详情P0用例")
    def test_shop_jujian_check_detail(self, login, anyuan, custEmployee: AgentInfo):
        """
        店长查看案源详情-居间环节-查看详情P0用例
        :param cust_shop:
        :return:
        """
        with allure.step("- 店长登录"):
            loginPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, custEmployee.shopRole)
            self.register_logout_cleanup(login, loginPage, custEmployee.shopName, custEmployee.shopRole)

        with allure.step("- 进入二手交易列表，选择第一个案子"):
            login.select_by_text(loginPage, "交易管理")
            login.select_by_text(loginPage, "二手交易")
            # anyuan.select_trade_condition(loginPage,"MT3100026060400002")
            tradeDetail = anyuan.choice_first_trade(loginPage, "MT31")
            self.register_page_cleanup(tradeDetail)
            login.check_page(tradeDetail)

        with allure.step("- 点击操作按钮"):
            operate_btn = tradeDetail.get_by_role("button", name="操作 ")
            has_btn = operate_btn.count() > 0
            if has_btn:
                operate_btn.first.click()
                login.check_page(tradeDetail)

        if has_btn:
            with allure.step("- 点击查看详情，检查报错"):
                jujianDetail = login.open_newpage_by_role(tradeDetail, "menuitem", "查看详情")
                self.register_page_cleanup(jujianDetail)
                login.check_page(jujianDetail)

            with allure.step("- 点击下一步，检查报错"):
                jujianDetail.get_by_role("button", name="下一步").click()
                login.check_page(jujianDetail)

            with allure.step("- 再次点击下一步，检查报错"):
                jujianDetail.get_by_role("button", name="下一步").click()
                login.check_page(jujianDetail)

            with allure.step("- 清理数据"):
                login.close_page(jujianDetail)

        with allure.step("- 清理数据"):
            login.close_page(tradeDetail)

        with allure.step("- 店长登出"):
            login.logout_agent(custEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-二手交易详情P0用例")
    def test_zj_trade_detail(self, login, anyuan, custEmployee: AgentInfo):
        """
        检查二手交易案件详情
        :param cust_shop:
        :return:
        """
        with allure.step("- 总监登录"):
            loginPage = login.agent_login(custEmployee.zjAcct, custEmployee.zjPwd, custEmployee.zjRole)
            self.register_logout_cleanup(login, loginPage, custEmployee.zjName, custEmployee.zjRole)

        with allure.step("- 检查详情-二手交易"):
            login.select_by_text(loginPage, "交易管理")
            login.select_by_text(loginPage, "二手交易")
            tradeDetail = anyuan.choice_first_trade(loginPage, "MT31")
            self.register_page_cleanup(tradeDetail)
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-解约信息"):
            login.select_by_text(tradeDetail, "解约信息")
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-诉讼信息"):
            login.select_by_text(tradeDetail, "诉讼信息")
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-业绩分成"):
            login.select_by_text(tradeDetail, "业绩分成")
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-投诉信息"):
            login.select_by_text(tradeDetail, "投诉信息")
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-缓发信息"):
            login.select_by_text(tradeDetail, "缓发信息")
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-风险信息"):
            login.select_by_text(tradeDetail, "风险信息")
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-环节负责人"):
            login.select_by_text(tradeDetail, "环节负责人")
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-日志信息"):
            login.select_by_text(tradeDetail, "日志信息")
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-材料信息"):
            login.select_by_text(tradeDetail, "材料信息")
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-代收代付"):
            login.select_by_text(tradeDetail, "代收代付")
            login.check_page(tradeDetail)

        with allure.step("- 检查二手交易详情TAB-收佣信息"):
            login.select_by_text(tradeDetail, "收佣信息")
            login.check_page(tradeDetail)

        with allure.step("- 清理数据"):
            login.close_page(tradeDetail)

        with allure.step("- 总监登出"):
            login.logout_manager(custEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-租赁交易详情P0用例")
    def test_shop_rent_trade_detail(self, login, anyuan, custEmployee: AgentInfo):
        """
        检查租赁交易详情
        :param cust_zj:
        :return:
        """
        with allure.step("- 总监登录"):
            loginPage = login.agent_login(custEmployee.zjAcct, custEmployee.zjPwd, custEmployee.zjRole)
            self.register_logout_cleanup(login, loginPage, custEmployee.zjName, custEmployee.zjRole)

        with allure.step("- 检查详情-租赁交易"):
            login.select_by_text(loginPage, "交易管理")
            login.select_by_text(loginPage, "租赁交易")
            tradeDetail = anyuan.choice_first_trade(loginPage, "ZT31")
            self.register_page_cleanup(tradeDetail)
            login.check_page(tradeDetail)

        if tradeDetail:
            with allure.step("- 检查二手交易详情TAB-解约信息"):
                login.select_by_text(tradeDetail, "解约信息")
                login.check_page(tradeDetail)

            with allure.step("- 检查二手交易详情TAB-诉讼信息"):
                login.select_by_text(tradeDetail, "诉讼信息")
                login.check_page(tradeDetail)

            with allure.step("- 检查二手交易详情TAB-业绩分成"):
                login.select_by_text(tradeDetail, "业绩分成")
                login.check_page(tradeDetail)

            with allure.step("- 检查二手交易详情TAB-投诉信息"):
                login.select_by_text(tradeDetail, "投诉信息")
                login.check_page(tradeDetail)

            with allure.step("- 检查二手交易详情TAB-缓发信息"):
                login.select_by_text(tradeDetail, "缓发信息")
                login.check_page(tradeDetail)

            with allure.step("- 检查二手交易详情TAB-风险信息"):
                login.select_by_text(tradeDetail, "风险信息")
                login.check_page(tradeDetail)

            with allure.step("- 检查二手交易详情TAB-环节负责人"):
                login.select_by_text(tradeDetail, "环节负责人")
                login.check_page(tradeDetail)

            with allure.step("- 检查二手交易详情TAB-日志信息"):
                login.select_by_text(tradeDetail, "日志信息")
                login.check_page(tradeDetail)

            with allure.step("- 检查二手交易详情TAB-材料信息"):
                login.select_by_text(tradeDetail, "材料信息")
                login.check_page(tradeDetail)

            with allure.step("- 检查二手交易详情TAB-代收代付"):
                login.select_by_text(tradeDetail, "代收代付")
                login.check_page(tradeDetail)

            with allure.step("- 检查二手交易详情TAB-收佣信息"):
                login.select_by_text(tradeDetail, "收佣信息")
                login.check_page(tradeDetail)

            with allure.step("- 清理数据"):
                login.close_page(tradeDetail)

        with allure.step("- 总监登出"):
            login.logout_manager(custEmployee.zjName, loginPage)
