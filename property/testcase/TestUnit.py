# -*- coding: utf-8 -*-
# @Time : 2025/9/2
# @Author : ruanyf1
import re

import allure
import pytest

from base.SessionPageFactory import SessionBundle
from login.page.model import AgentInfo


@allure.feature("房源P0用例检查")
class TestPropertyCheckP0Unit:


    # @pytest.mark.P4
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-二手房源列表P0用例")
    def test_agent_property_1(self, property_efftive_no):
        """
        二手房源P0用例检查
        :param agent_session:
        :return:
        """
        print(1234)

