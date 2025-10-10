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

# 附件图片
image_path = file_path('property', 'data', 'upload.png')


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

    @pytest.mark.P1
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("创建二手案源")
    @pytest.mark.run(order=1)
    @pytest.mark.parametrize("customer_sale_no",
                             [{"phone": "13807949696"}], indirect=True)
    def test_create_ershou_anyuan(self,
                                  login,
                                  homePage,
                                  anyuan,
                                  anyuanDetail,
                                  customer,
                                  custSearch,
                                  caseData,
                                  proFlow,
                                  property_efftive_no,
                                  customer_sale_no,
                                  custEmployee: AgentInfo):
        with allure.step("1.经纪人创建二手案源"):
            # property_efftive_no = 'TWS2025082200002'
            # customer_sale_no = 'K0001406295'
            agentLogin = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, HOME_ENV_URL)
            custSearch.search_customer_byNo(customer_sale_no)
            customerDetailPage = custSearch.choice_first_customer(agentLogin, "agent")
            anyuanPopPage = anyuanDetail.create_anyuan(customerDetailPage)
            jujianPage = anyuanDetail.edit_anyuan(anyuanPopPage, property_efftive_no)

        with allure.step("2.经纪人制作合同-房源已签约信息"):
            anyuanDetail.make_contact_step1(jujianPage)

        with allure.step("3.经纪人制作合同-交易与贷款信息"):
            anyuanDetail.make_contact_step2(jujianPage)

        with allure.step("4.经纪人制作合同-补充、违约及其他条款"):
            anyuanDetail.make_contact_step3(jujianPage, image_path)
            login.close_page(jujianPage)
            login.close_page(anyuanPopPage)
            login.close_page(customerDetailPage)
            login.logout_agent(custEmployee.agentName, agentLogin)

        with allure.step("5.店长审核签字合同"):
            shopPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, HOME_ENV_URL)
            login.close_popup(shopPage, "Close")
            login.close_duty_popup(shopPage)
            flowSearchPage = homePage.open_flow_center(shopPage, "待我处理")
            flowAuditPage = proFlow.flow_center(flowSearchPage, flow_type="交易流程", key_word="居间签字合同审批")
            proFlow.flow_center_trade_audit_base(newPage=flowAuditPage, role="店长", key_word="居间签字合同审批")
            login.close_page(flowSearchPage)
            login.logout_agent(custEmployee.shopName, shopPage)

        with allure.step("6.总监审核签字合同"):
            zjLoginPage = login.agent_login(custEmployee.zjAcct, custEmployee.zjPwd, HOME_ENV_URL)
            login.close_popup(shopPage, "Close")
            login.close_duty_popup(shopPage)
            proFlow.flow_center_mananger(zjLoginPage)
            flowAuditPage = proFlow.flow_center(zjLoginPage, flow_type="交易流程", key_word="居间签字合同审批")
            proFlow.flow_center_trade_audit_manager(flowAuditPage, "总监")
            login.logout_manager(custEmployee.zjName, zjLoginPage)
