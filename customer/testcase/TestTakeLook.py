# -*- coding: utf-8 -*-
# @Time : 2026/1/14
# @Author : ruanyf1
import allure
import pytest
from login.page.model import AgentInfo
from setting import CUST_PHONE_TAKE_LOOK_SALE, CUST_PHONE_TAKE_LOOK_RENT
from utils.BaseTool import file_path

"""
客源带看
"""
# 附件图片
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("客源发起约带看")
class TestTakeLook:

    @pytest.mark.P2
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人买卖带看")
    @pytest.mark.parametrize("customer_sale_no",
                             [{"phone": CUST_PHONE_TAKE_LOOK_SALE}], indirect=True)
    def test_ershou_take_look(self,
                              login,
                              takeLook,
                              custSearch,
                              custDetail,
                              customer_sale_no,
                              property_efftive_no,
                              custEmployee: AgentInfo):

        with allure.step("1.经纪人打开客源详情页面"):
            # customer_sale_no = 'K0001406940'
            # property_efftive_no = 'TWS2026070600005'
            agentLogin = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, custEmployee.agentRole)
            custSearch.search_customer_byNo(customer_sale_no)
            customerDetailPage = custSearch.choice_first_customer(agentLogin, "agent")

        with allure.step("2.经纪人发起约带看"):
            yuekanPage = takeLook.start_take_look(customerDetailPage, property_efftive_no)

        with allure.step("3.经纪人填写带看内容"):
            takeLook.fill_take_look_content(yuekanPage, image_path)
            login.close_page(yuekanPage)

        with allure.step("4.经纪人检查带看记录"):
            custDetail.take_look_tab_select(customerDetailPage)
            login.check_page(customerDetailPage)

        with allure.step("5.经纪人检查带看反馈"):
            feedbackPage, dkNum = custDetail.take_look_tab_feedback(customerDetailPage)
            login.check_page(customerDetailPage)
            login.close_page(feedbackPage)

        with allure.step("6.经纪人退出登录"):
            login.close_page(customerDetailPage)
            login.logout_agent(custEmployee.agentName, agentLogin)

        with allure.step("7.店长审批挂牌委托流程"):
            shopPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, custEmployee.shopRole)
            auditPage = takeLook.take_look_audit(shopPage, dkNum, image_path)

        with allure.step("8.店长退出登录"):
            login.close_page(auditPage)
            login.logout_agent(custEmployee.shopName, shopPage)

    @pytest.mark.P2
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人租赁带看")
    @pytest.mark.parametrize("customer_rent_no",
                             [{"phone": CUST_PHONE_TAKE_LOOK_RENT}], indirect=True)
    def test_rent_take_look(self,
                            login,
                            takeLook,
                            custSearch,
                            custDetail,
                            customer_rent_no,
                            property_rent_no,
                            custEmployee: AgentInfo):

        with allure.step("1.经纪人打开客源详情页面"):
            # customer_rent_no = 'K0001406941'
            # property_rent_no = 'TWZ2026070700004'

            agentLogin = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, custEmployee.agentRole)
            custSearch.search_customer_byNo(customer_rent_no)
            customerDetailPage = custSearch.choice_first_customer(agentLogin, "agent")

        with allure.step("2.经纪人发起约带看"):
            yuekanPage = takeLook.start_take_look(customerDetailPage, property_rent_no)

        with allure.step("3.经纪人填写带看内容"):
            takeLook.fill_take_look_content(yuekanPage, image_path)
            login.close_page(yuekanPage)

        with allure.step("4.经纪人检查带看记录"):
            dkNum = custDetail.take_look_tab_select(customerDetailPage)
            login.check_page(customerDetailPage)

        with allure.step("5.经纪人检查带看反馈"):
            feedbackPage, dkNum = custDetail.take_look_tab_feedback(customerDetailPage)
            login.check_page(customerDetailPage)
            login.close_page(feedbackPage)

        with allure.step("6.经纪人退出登录"):
            login.close_page(customerDetailPage)
            login.logout_agent(custEmployee.agentName, agentLogin)

        with allure.step("7.店长审批挂牌委托流程"):
            shopPage = login.agent_login(custEmployee.shopAcct, custEmployee.shopPwd, custEmployee.shopRole)
            auditPage = takeLook.take_look_audit(shopPage, dkNum, image_path)

        with allure.step("8.店长退出登录"):
            login.close_page(auditPage)
            login.logout_agent(custEmployee.shopName, shopPage)
