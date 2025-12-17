# -*- coding: utf-8 -*-
# @Time : 2025/12/17
# @Author : ruanyf1

import allure
import pytest

from login.page.model import AgentInfo
from setting import HOME_ENV_URL


class TestUnit:

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长首页白板用例检查")
    def test_shop_write_board(self,
                              login,
                              homePage,
                              proEmployee: AgentInfo) -> None:
        """
        检查首页P0用例
        :param login:
        :param homePage:
        :return:
        """
        with allure.step("1.登录打开首页"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, HOME_ENV_URL)
            login.check_page(loginPage)
