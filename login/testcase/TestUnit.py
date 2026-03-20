# -*- coding: utf-8 -*-
# @Time : 2026/2/13
# @Author : ruanyf1
import allure
import pytest

from login.page.model import AgentInfo


@allure.feature("业务首页工作台")
class TestAgentHomePageP0UIIT:

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("登录测试")
    def test_agent_home_middle_module(self,
                                      login,
                                      homePage,
                                      proEmployee: AgentInfo) -> None:
        """
        包含：白板、人资数据、商机、权益、消息、人员分、积分、业绩排名、考勤、行程、团队战报、聚焦好房、必看好房
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.登录检查首次加载页面"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            login.check_page(loginPage)

        with allure.step("21.经纪人登出系统"):
            login.logout_agent(proEmployee.zjName, loginPage)
