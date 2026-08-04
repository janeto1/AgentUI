# -*- coding: utf-8 -*-
# @Time : 2026/3/2
# @Author : ruanyf1

import allure
import pytest
from login.page.model import AgentInfo

"""
二手房源发起实勘
"""


@allure.feature("二手房源发起实勘")
class TestSurvey:

    @pytest.mark.P1
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人二手房源发起实勘")
    def test_agent_apply_survey(self,
                                login,
                                proSearch,
                                proDetail,
                                property_efftive_no,
                                proEmployee: AgentInfo
                                ) -> None:
        """
        二手房实勘: 仅验证经纪人实勘发起
        :param login:
        :param proSearch:
        :param proDetail:
        :param property_efftive_no:
        :param proEmployee:
        :return:
        """
        with allure.step("1.经纪人登录系统"):
            agentPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)

        with allure.step("2.经纪人打开房源详情页，并发起照片及VR流程"):
            proSearch.select_property_byNo(property_efftive_no, "买卖")
            detailPage = proSearch.choice_first_property()

        with allure.step("3.经纪人发起实勘管理-预约实勘"):
            proDetail.start_picture_flow(detailPage)

        with allure.step("4.经纪人发起实勘管理-检查实勘发起是否成功"):
            picCnt = proDetail.check_picture_flow(detailPage)
            assert (picCnt > 0, "实勘发起失败")

        with allure.step("4.经纪人登出系统"):
            proDetail.close_page(detailPage)
            login.logout_agent(proEmployee.agentName, agentPage)
