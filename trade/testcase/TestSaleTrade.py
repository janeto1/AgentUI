# -*- coding: utf-8 -*-
# @Time : 2025/8/29
# @Author : ruanyf1
import logging

import allure
import pytest
from utils.YamlParse import YamlParse as yp
from login.page.model import AgentInfo
from setting import HOME_ENV_URL
from utils.BaseTool import file_path


@allure.feature("制作二手居间合同")
class TestSaleTrade:

    @pytest.fixture(scope="class")
    def caseData(self, ):
        """
        加载yaml测试数据
        :param request:
        :return:
        """
        data = yp.read_yaml(file_path('trade', 'data', 'DataJuJian.yaml'), 'ershou')
        return data

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("创建二手案源")
    @pytest.mark.run(order=1)
    # @pytest.mark.parametrize("customer_sale_no",
    #                          [{"phone": "15000226669"}], indirect=True)
    def test_create_ershou_anyuan(self,
                                  login,
                                  homePage,
                                  anyuan,
                                  customer,
                                  custSearch,
                                  caseData,
                                  # property_efftive_no,
                                  # customer_sale_no,
                                  custEmployee: AgentInfo):
        with allure.step("1.创建房源"):
            property_efftive_no = 'TWS2025090100002'
            customer_sale_no = 'K0001406266'
            agentLogin = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, HOME_ENV_URL)
            custSearch.search_customer_byNo(customer_sale_no)
            customerDetailPage = custSearch.choice_first_customer(agentLogin)
            anyuanPage = anyuan.create_anyuan(customerDetailPage)
            anyuan.edit_anyuan(anyuanPage, property_efftive_no)
