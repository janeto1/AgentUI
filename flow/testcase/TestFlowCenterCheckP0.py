# -*- coding: utf-8 -*-
# @Time : 2025/9/11
# @Author : ruanyf1

"""
流程中心P0用例
管理后台：
    功能菜单：流程中心-待我处理、我发起的、我已处理、抄送我的、流程查询、发起流程
    角色：总监
"""
import allure
import pytest

from login.page.model import AgentInfo
from setting import HOME_ENV_URL


@allure.feature("流程中心P0用例检查")
class TestFlowCenterCheckP0:

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("流程中心P0用例检查")
    @pytest.mark.run(order=1)
    def test_zj_flow_center_check(self,
                               login,
                               flowCenter,
                               proEmployee: AgentInfo) -> None:
        """
        检查流程中心P0用例
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.打开流程中心检查-待我处理"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, HOME_ENV_URL)
            login.close_popup(loginPage, "Close")
            login.close_duty_popup(loginPage)
            flowCenter.open_flow_menu(loginPage)
            login.select_by_text(loginPage, "待我处理")
            login.check_page(loginPage)

        with allure.step("2.检查流程中心-我发起的"):
            login.select_by_role(loginPage, "menuitem", "我发起的")
            login.check_page(loginPage)

        with allure.step("3.检查流程中心-我已处理"):
            login.select_by_role(loginPage, "menuitem", "我已处理")
            login.check_page(loginPage)

        with allure.step("4.检查流程中心-我已处理-打开第一条流程查看"):
            flowDetailPage = flowCenter.chocie_first_flow(loginPage)
            login.check_page(flowDetailPage)
            login.close_page(flowDetailPage)

        with allure.step("5.检查流程中心-抄送我的"):
            login.select_by_role(loginPage, "menuitem", "抄送我的")
            login.check_page(loginPage)

        with allure.step("6.检查流程中心-流程查询"):
            login.select_by_role(loginPage, "menuitem", "流程查询")
            login.check_page(loginPage)

        with allure.step("7.检查流程中心-流程统计"):
            login.select_by_text(loginPage, "发起流程")
            login.check_page(loginPage)

        with allure.step("8.清理数据"):
            login.logout_manager(proEmployee.zjName, loginPage)
