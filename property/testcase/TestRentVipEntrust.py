# -*- coding: utf-8 -*-
# @Time : 2025/8/27
# @Author : ruanyf1
import allure
import pytest

from login.page.model import AgentInfo
from setting import *
from utils.BaseTool import file_path
from utils.YamlParse import YamlParse as yp

"""
上架租赁房源+VIP委托+房源下架
"""

# 附件图片
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("租赁房源VIP委托")
class TestRentVIPEntrust:
    @pytest.fixture(scope="class")
    def caseData(self, ):
        """
        加载yaml测试数据
        :param request:
        :return:
        """
        data = yp.read_yaml(file_path('property', 'data', 'DataSaleVipEntrust.yaml'), 'RentVIPEntrust')
        return data[0]

    @pytest.mark.P2
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("租赁房源-经纪人发起VIP委托-打印空白协议")
    @pytest.mark.dependency(name="rent_vip_entrust")
    def test_rent_vip_entrust(self,
                              caseData,
                              login,
                              proSearch,
                              proDetail,
                              proFlow,
                              homePage,
                              property_rent_no,
                              proEmployee: AgentInfo) -> None:
        """
        经纪人发起VIP委托
        :param caseData: 测试数据
        :param login: 登录对象
        :param proSearch: 房源查询对象
        :param proDetail: 房源详情对象
        :param flow: 工作流对象
        :param property_efftive_no: 房源编号
        :return:
        """
        # property_rent_no = "TWZ2026070700003"
        login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
        with allure.step("1.经纪人根据房源编号搜索，选择第一套房源"):
            proSearch.select_property_byNo(property_rent_no, "租赁")
            newPage = proSearch.choice_first_property()

        with allure.step("2.预防页面提示操作过于频繁"):
            newPage.wait_for_timeout(2000)

        with allure.step("3.经纪人点击房源委托，选择VIP委托"):
            proDetail.select_entrust_type(newPage, '申请VIP委托')
            makePage = proFlow.flow_common_blank_entrust(newPage)

        with allure.step("4.经纪人发起申请打印流程"):
            proFlow.flow_agent_apply_print(makePage, image_path)
            login.logout_agent(proEmployee.agentName, newPage)
            login.close_page(newPage)

        with allure.step("5.总监审批申请打印流程"):
            ZJLoginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            proFlow.flow_center_mananger(ZJLoginPage)
            flowAuditPage = proFlow.flow_center(ZJLoginPage, flow_type="房客源流程", key_word="房源委托打印申请")
            proFlow.flow_center_audit_manager(flowAuditPage, "总监")
            login.logout_manager(proEmployee.zjName, ZJLoginPage)

        with allure.step("6.经纪人重新进入委托"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            newMakePage = proFlow.flow_agent_operation(loginPage, property_rent_no, "租赁")

        with allure.step("7.经纪人发起VIP委托流程"):
            proFlow.flow_common_entrust_flow(newMakePage, "租赁")
            proFlow.flow_rent_vip_entrust_house(newMakePage)
            proFlow.flow_rent_vip_entrust_certificate(newMakePage, caseData)
            proFlow.flow_rent_vip_entrust(newMakePage, caseData)
            proFlow.flow_common_entrust_upload(newMakePage, image_path)
            login.logout_agent(proEmployee.agentName, loginPage)

        with allure.step("8.店长审批VIP委托流程"):
            shopPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            flowSearchPage = homePage.open_flow_center(shopPage, "待我处理")
            flowAuditPage = proFlow.flow_center(flowSearchPage, flow_type="房客源流程", key_word="租赁VIP委托申请")
            proFlow.flow_center_audit_base(newPage=flowAuditPage, role="店长", key_word="租赁VIP委托申请")
            login.close_page(flowSearchPage)
            login.logout_agent(proEmployee.shopName, shopPage)

        with allure.step("9.总监审核"):
            ZJLoginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            proFlow.flow_center_mananger(ZJLoginPage)
            flowAuditPage = proFlow.flow_center(ZJLoginPage, flow_type="房客源流程", key_word="租赁VIP委托申请")
            proFlow.flow_center_audit_manager(flowAuditPage, "总监")
            login.logout_manager(proEmployee.zjName, ZJLoginPage)

    @pytest.mark.P2
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("VIP委托数据检查")
    @pytest.mark.dependency(depends=["rent_vip_entrust"])
    def test_check_rent_vip_entrust(self,
                                    caseData,
                                    login,
                                    proSearch,
                                    proDetail,
                                    property_rent_no,
                                    proEmployee: AgentInfo
                                    ) -> None:
        """
        检查列表、详情、权益人、委托记录标签展示是否正确
        :param login: 登录对象
        :param proSearch: 房源查询对象
        :param proDetail: 房源详情对象
        :param property_efftive_no: 房源编号
        :return:
        """
        # property_rent_no = "TWZ2026070700003"
        assertEntustName = "VIP委托"
        with allure.step("1.经纪人打开我的房源"):
            agentLoginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            proSearch.select_property_byNo(property_rent_no, "租赁")

        with allure.step("2.经纪人检查列表标签"):
            listLables = proSearch.select_entrust_property(agentLoginPage, property_rent_no, assertEntustName)
            assert listLables.is_visible()

        with allure.step("3.经纪人房源详情，检查顶部房源标签"):
            newPage = proSearch.choice_first_property()
            topTitles = proDetail.property_top_title(newPage, assertEntustName)
            assert topTitles.is_visible()

        # 租赁去掉了权益人 20260708
        # with allure.step("4.经纪人房源详情，打开权益人Tab，检查委托权益"):
        #     profitName = proDetail.property_profit_tab(newPage, "VIP委托")
        #     assert proEmployee.agentName in profitName

        with allure.step("5.经纪人房源详情，打开委托记录Tab,检查委托记录"):
            entrustInfo = proDetail.property_entrust_tab(newPage, assertEntustName)
            assert entrustInfo.is_visible()

        with allure.step("6.经纪人关闭业务操作窗口"):
            login.close_page(newPage)
            login.logout_agent(proEmployee.agentName, agentLoginPage)
