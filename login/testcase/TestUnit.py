import allure
import pytest

from base.BaseTestCase import BaseTestCase
from login.page.model import AgentInfo


@allure.feature("业务首页工作台")
class TestHomeUnit(BaseTestCase):

    # @pytest.mark.P4
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-首页中间模块检查")
    def test_zj_home_middle_module(self, login, homePage, proEmployee: AgentInfo) -> None:
        """
        包含：白板、人资数据、消息、业绩排名、考勤、行程、团队数据、盘点、团队战报、聚焦好房、必看好房
        :param pro_zj:
        :return:
        """

        with allure.step("- 总监登录"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
        with allure.step("- 总监登出"):
            login.logout_agent(proEmployee.shopName, loginPage)
