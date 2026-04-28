# -*- coding: utf-8 -*-
# @Time : 2025/12/6
# @Author : ruanyf1
import allure
import pytest

from login.page.model import AgentInfo
from utils.BaseTool import file_path

# 附件图片
image_path = file_path('property', 'data', 'upload.png')
vedio_path = file_path('property', 'data', 'meeting_01_20240808190025200.mp4')


@allure.feature("房源发布")
class TestPropertyQuickPublish:

    @pytest.mark.P4
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("买卖二手房源快速发布外网")
    def test_property_quick_publish(self,
                                    login,
                                    proSearch,
                                    proDetail,
                                    proFlow,
                                    homePage,
                                    property_efftive_no,
                                    proEmployee: AgentInfo):
        """
        买卖二手房源快速发布外网
        :param login: 
        :param proSearch: 
        :param proDetail: 
        :param proEmployee: 
        :return: 
        """
        # property_efftive_no = "TWS2025121100003"
        with allure.step("1.经纪人登录系统"):
            agentPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)

        with allure.step("2.经纪人打开房源详情页，并发起照片及VR流程"):
            proSearch.select_property_byNo(property_efftive_no, "买卖")
            detailPage = proSearch.choice_first_property()
            proFlow.flow_image_vr(detailPage, image_path, vedio_path)
            login.close_page(detailPage)
            login.logout_agent(proEmployee.agentName, agentPage)

        with allure.step("3.店长审核实勘图片视频修改申请流程"):
            shopPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            flowSearchPage = homePage.open_flow_center(shopPage, "待我处理")
            flowAuditPage = proFlow.flow_center(flowSearchPage, flow_type="房客源流程",
                                                key_word="实勘图片视频修改申请流程")
            proFlow.flow_center_audit_base(newPage=flowAuditPage, role="店长", key_word="实勘图片视频修改申请流程")
            login.close_page(flowSearchPage)
            login.logout_agent(proEmployee.shopName, shopPage)

        with allure.step("4.经纪人编辑发布外网信息"):
            agentPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            proSearch.select_property_byNo(property_efftive_no, "买卖")
            detailPage = proSearch.choice_first_property()
            proDetail.edit_publish_message(detailPage)

        with allure.step("5.经纪人发布房源至外网"):
            proDetail.publish_by_sale(detailPage)
            login.close_page(detailPage)
            login.logout_agent(proEmployee.agentName, agentPage)

    @pytest.mark.P3
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("租赁房源快速发布外网")
    def test_property_rent_quick_publish(self,
                                         login,
                                         proSearch,
                                         proDetail,
                                         proFlow,
                                         homePage,
                                         property_rent_no,
                                         proEmployee: AgentInfo):
        """
        租赁房源快速发布外网
        :param login:
        :param proSearch:
        :param proDetail:
        :param proEmployee:
        :return:
        """
        with allure.step("1.经纪人登录系统"):
            agentPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)

        with allure.step("2.经纪人打开房源详情页，并发起照片及VR流程"):
            proSearch.select_property_byNo(property_rent_no, "租赁")
            detailPage = proSearch.choice_first_property()
            proFlow.flow_image_vr(detailPage, image_path, vedio_path)
            login.close_page(detailPage)
            login.logout_agent(proEmployee.agentName, agentPage)

        with allure.step("3.店长审核实勘图片视频修改申请流程"):
            shopPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            flowSearchPage = homePage.open_flow_center(shopPage, "待我处理")
            flowAuditPage = proFlow.flow_center(flowSearchPage, flow_type="房客源流程",
                                                key_word="实勘图片视频修改申请流程")
            proFlow.flow_center_audit_base(newPage=flowAuditPage, role="店长", key_word="实勘图片视频修改申请流程")
            login.close_page(flowSearchPage)
            login.logout_agent(proEmployee.shopName, shopPage)

        with allure.step("4.经纪人编辑发布外网信息"):
            agentPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            proSearch.select_property_byNo(property_rent_no, "租赁")
            detailPage = proSearch.choice_first_property()
            proDetail.edit_publish_rent_message(detailPage)

        with allure.step("5.经纪人发布房源至外网"):
            proDetail.publish_by_sale(detailPage)
            login.close_page(detailPage)
            login.logout_agent(proEmployee.agentName, agentPage)
