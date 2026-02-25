# -*- coding: utf-8 -*-
# @Time : 2026/2/13
# @Author : ruanyf1
import allure
import pytest

from login.page.model import AgentInfo
from setting import HOME_ENV_URL


@allure.feature("业务首页P0用例检查")
class TestAgentHomePageP0:

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人首页检查")
    def test_agent_home_page(self,
                             login,
                             homePage,
                             proEmployee: AgentInfo) -> None:
        """
        经纪人首页p0检查
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.登录检查首次加载页面"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, HOME_ENV_URL)
            login.check_page(loginPage)
        login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长首页检查")
    def test_shop_home_page(self,
                            login,
                            homePage,
                            proEmployee: AgentInfo) -> None:
        """
        店长首页P0检查
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.登录检查首次加载页面"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, HOME_ENV_URL)
            login.check_page(loginPage)
        login.logout_agent(proEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监首页检查")
    def test_zj_home_page(self,
                          login,
                          homePage,
                          proEmployee: AgentInfo) -> None:
        """
        总监首页检查
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.登录检查首次加载页面"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, HOME_ENV_URL)
            login.check_page(loginPage)
        login.logout_manager(proEmployee.zjName, loginPage)

    @pytest.mark.skip(reason="暂无副总测试账号")
    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("副总首页检查")
    def test_fz_home_page(self,
                          login,
                          homePage,
                          proEmployee: AgentInfo) -> None:
        """
        副总首页检查
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.登录检查首次加载页面"):
            loginPage = login.agent_login(proEmployee.fzAcct, proEmployee.fzPwd, HOME_ENV_URL)
            login.check_page(loginPage)
        login.logout_manager(proEmployee.fzName, loginPage)
