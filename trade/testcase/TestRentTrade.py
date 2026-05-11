# -*- coding: utf-8 -*-
# @Time : 2025/11/24
# @Author : ruanyf1
import allure
import pytest
from login.page.model import AgentInfo
from setting import CUST_PHONE, TRADE_PHONE
from utils.BaseTool import file_path

# 附件图片
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("制作租赁合同")
class TestRentTrade:

    @pytest.mark.P3
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("经纪人创建租赁合同-签约完成")
    @pytest.mark.parametrize("customer_rent_no",
                             [{"phone": TRADE_PHONE}], indirect=True)
    def test_create_rent_contract(self,
                                  login,
                                  homePage,
                                  anyuan,
                                  anyuanDetail,
                                  customer,
                                  custSearch,
                                  proFlow,
                                  property_rent_no,
                                  customer_rent_no,
                                  custEmployee: AgentInfo):
        with allure.step("1.经纪人创建租赁合同"):
            # property_rent_no='TWZ2026042800005'
            # customer_rent_no='K0001406700'
            agentLogin = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, custEmployee.agentRole)
            custSearch.search_customer_byNo(customer_rent_no)
            customerDetailPage = custSearch.choice_first_customer(agentLogin, "agent")
            anyuanPopPage = anyuanDetail.create_anyuan(customerDetailPage, "创建租赁案源")
            jujianPage = anyuanDetail.edit_anyuan_rent(anyuanPopPage, property_rent_no + "-1")

        with allure.step("2.经纪人制作合同"):
            anyuanDetail.make_contact_rent_step1(jujianPage, image_path)
            login.close_page(jujianPage)
            login.close_page(anyuanPopPage)
            login.close_page(customerDetailPage)
            login.logout_agent(custEmployee.agentName, agentLogin)

        with allure.step("3.店长审核签字合同"):
            shopPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, custEmployee.shopRole)
            flowSearchPage = homePage.open_flow_center(shopPage, "待我处理")
            flowAuditPage = proFlow.flow_center(flowSearchPage, flow_type="交易流程", key_word="租赁签字合同审批")
            proFlow.flow_center_trade_audit_base(newPage=flowAuditPage, role="店长", key_word="租赁签字合同审批")
            login.close_page(flowSearchPage)
            login.logout_agent(custEmployee.shopName, shopPage)
