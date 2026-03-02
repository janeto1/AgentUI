# -*- coding: utf-8 -*-
# @Time : 2025/12/17
# @Author : ruanyf1

import allure
import pytest

from login.page.model import AgentInfo


class TestUnit:


    # @pytest.mark.P4
    @allure.story("验证登录时间")
    def test_login_time(self,
                        login,
                        homePage,
                        proEmployee: AgentInfo) -> None:
        """
        包含：白板、人资数据、消息、业绩排名、考勤、行程、团队数据、盘点、团队战报、聚焦好房、必看好房
        :param login: 角色编号 {0:'ml', 1: 'agent', 2: 'shop', 3: 'zj', 4: 'fz', 5: 'syz'}
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.登录"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd,proEmployee.shopRole)
        with allure.step("2.退出"):
            login.logout_agent(proEmployee.shopName,loginPage)
