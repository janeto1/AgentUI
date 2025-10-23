# -*- coding: utf-8 -*-
# @Time : 2025/10/23
# @Author : ruanyf1
"""
经纪人录入房源
"""
import time

import allure
import pytest

from login.page.model import AgentInfo
from setting import HOME_ENV_URL
from utils.BaseTool import file_path, match_url_value
from utils.DataHanding import DataHandler

# 附件图片
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("录入房源")
class TestAddProperty:

    @pytest.mark.P1
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房房源下架")
    @pytest.mark.run(order=1)
    @pytest.mark.dependency(name="sale_down")
    def test_sale_property_down(self,
                                login,
                                homePage,
                                proSearch,
                                proDetail,
                                proFlow,
                                property_efftive_no,
                                proEmployee: AgentInfo):
        """
        二手房房源下架
        :param caseData: 测试数据
        :param login: 登录对象
        :param proSearch: 房源查询对象
        :param proDetail: 房源详情对象
        :param proEntrust: 委托流程对象
        :param flow: 工作流对象
        :param property_efftive_no: 房源编号
        :return:
        """
        with allure.step("1.查询下架房源"):
            agentLoginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, HOME_ENV_URL)
            proSearch.select_property_byNo(property_efftive_no, "买卖")
            newPage = proSearch.choice_first_property()
            downPage = proDetail.property_options("申请下架", newPage)

        with allure.step("2.发起下架流程"):
            proFlow.flow_submit_property_unshelf(downPage, image_path)

        with allure.step("3.关闭业务操作窗口"):
            login.close_page(downPage)
            login.logout_agent(proEmployee.agentName, newPage)
            login.close_page(newPage)

        with allure.step("店长审批房源下架流程"):
            shopPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, HOME_ENV_URL)
            homePage.home_pop_close(shopPage)
            flowSearchPage = homePage.open_flow_center(shopPage, "待我处理")
            flowAuditPage = proFlow.flow_center(flowSearchPage, flow_type="房客源流程", key_word="房源下架流程")
            proFlow.flow_center_audit_base(newPage=flowAuditPage, role="店长", key_word="买卖房源下架流程")

        with allure.step("关闭业务操作窗口"):
            login.close_page(flowSearchPage)
            login.logout_agent(proEmployee.shopName, shopPage)

    @pytest.mark.P1
    @allure.story("经纪人-录入求租房源")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.run(order=2)
    def test_add_rent_property(self, property_rent_no):
        """
        录入求租房源
        :return:
        """
        with allure.step("执行房源录入"):
            pass

    @pytest.mark.P1
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源重新上架")
    @pytest.mark.run(order=3)
    @pytest.mark.dependency(depends=["sale_down"])
    def test_sale_property_up(self,
                              login,
                              homePage,
                              proSearch,
                              proDetail,
                              proFlow,
                              property_efftive_no,
                              proEmployee: AgentInfo):
        """
        二手房源重新上架
        :param login:
        :param homePage:
        :param proSearch:
        :param proDetail:
        :param proFlow:
        :param property_efftive_no:
        :param proEmployee:
        :return:
        """

        with allure.step("1.查询房源"):
            agentLoginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, HOME_ENV_URL)
            proSearch.select_property_byNo(property_efftive_no, "买卖", "下架")
            newPage = proSearch.choice_first_property()
            upShelfPage = proDetail.property_options("重新上架", newPage)

        with allure.step("2.提交重新上架"):
            proDetail.submit_property_upshelf(upShelfPage, "重新上架", image_path)
            currUrl = login.get_curr_url(upShelfPage)
            pattern = r'propertyEffectiveNo=([^&]*)'
            propertyEffectiveNo = match_url_value(pattern, currUrl)
            DataHandler.write_data_to_file('property', propertyEffectiveNo, '二手房重新上架')

        with allure.step("3.关闭操作页面"):
            login.close_page(newPage)
            login.logout_agent(proEmployee.agentName, upShelfPage)
            login.close_page(upShelfPage)

        with allure.step("4.店长审核"):
            shopPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, HOME_ENV_URL)
            homePage.home_pop_close(shopPage)
            proSearch.select_property_byNo(property_efftive_no, "买卖", "待确认")
            shopPage = proSearch.choice_first_property()
            proDetail.audit_property(shopPage, "重新上架")
            headers = login.api_headers(shopPage, "agent")
            time.sleep(2)  # 等待数据回写至ES

        with allure.step("5.检查房源"):
            propertyList = proSearch.api_property_search(headers=headers,
                                                         propertyEffectiveNo=property_efftive_no,
                                                         tradeType=1)
            assert len(propertyList) == 1  # 断言新增房源成功
            login.logout_agent(proEmployee.shopName, shopPage)
            login.close_page(shopPage)
