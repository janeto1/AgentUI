# -*- coding: utf-8 -*-
# Author：ruanyf1
# Date ：2024/6/15 22:15
import allure
import pytest

from login.page.model import AgentInfo
from setting import *
from utils.BaseTool import file_path
from utils.YamlParse import YamlParse as yp

"""
上架二手房源+VIP委托
"""

# 附件图片
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("二手房源VIP委托")
class TestSaleVipEntrust:
    @pytest.fixture(scope="class")
    def caseData(self, ):
        """
        加载yaml测试数据
        :return:
        """
        data = yp.read_yaml(file_path('property', 'data', 'DataSaleVipEntrust.yaml'), 'VIPEntrust')
        return data[0]

    @pytest.mark.P2
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源-经纪人发起VIP委托-打印空白协议")
    @pytest.mark.dependency(name="sale_vip_entrust")
    def test_vip_entrust(self,
                         caseData,
                         login,
                         proSearch,
                         proDetail,
                         proFlow,
                         homePage,
                         # property_efftive_no,
                         proEmployee: AgentInfo
                         ) -> None:
        """
        经纪人发起VIP委托
        :param caseData: 测试数据
        :param login: 登录对象
        :param proSearch: 房源查询对象
        :param proDetail: 房源详情对象
        :param proEntrust: 委托流程对象
        :param flow: 工作流对象
        :param property_efftive_no: 房源编号
        :return:
        """
        property_efftive_no = "TWS2026053000003"
        amount = 0

        with allure.step("1.经纪人根据房源编号搜索，选择第一套房源"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            proSearch.select_property_byNo(property_efftive_no, "买卖")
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
            newMakePage = proFlow.flow_agent_operation(loginPage, property_efftive_no)

        with allure.step("7.经纪人发起VIP委托流程"):
            proFlow.flow_common_entrust_flow(newMakePage, "买卖")
            proFlow.flow_vip_entrust_house(newMakePage)
            proFlow.flow_vip_entrust_certificate(newMakePage, "买卖", caseData)
            proFlow.flow_vip_entrust(newMakePage, caseData)
            proFlow.flow_vip_sign(newMakePage)
            proFlow.flow_vip_entrust_pay(newMakePage, amount, caseData)
            proFlow.flow_vip_entrust_upload(newMakePage, image_path, amount)
            login.logout_agent(proEmployee.agentName, loginPage)

        with allure.step("8.店长审批VIP委托流程"):
            shopPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            flowSearchPage = homePage.open_flow_center(shopPage, "待我处理")
            flowAuditPage = proFlow.flow_center(flowSearchPage, flow_type="房客源流程", key_word="VIP委托申请")
            proFlow.flow_center_audit_base(newPage=flowAuditPage, role="店长", key_word="VIP委托申请")
            login.close_page(flowSearchPage)
            login.logout_agent(proEmployee.shopName, shopPage)

        with allure.step("9.总监审核"):
            ZJLoginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            proFlow.flow_center_mananger(ZJLoginPage)
            flowAuditPage = proFlow.flow_center(ZJLoginPage, flow_type="房客源流程", key_word="VIP委托申请")
            proFlow.flow_center_audit_manager(flowAuditPage, "总监")
            login.logout_manager(proEmployee.zjName, ZJLoginPage)

        with allure.step("10.副总审核"):
            FZLoginPage = login.agent_login(proEmployee.fzAcct, proEmployee.fzPwd, proEmployee.fzRole)
            proFlow.flow_center_mananger(FZLoginPage)
            flowAuditPage = proFlow.flow_center(FZLoginPage, flow_type="房客源流程", key_word="VIP委托申请")
            proFlow.flow_center_audit_manager(flowAuditPage, "副总")
            login.logout_manager(proEmployee.fzName, FZLoginPage)

    @pytest.mark.P2
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("VIP委托数据检查")
    @pytest.mark.dependency(depends=["sale_vip_entrust"])
    def test_check_vip_entrust(self,
                               caseData,
                               login,
                               proSearch,
                               proDetail,
                               property_efftive_no,
                               proEmployee: AgentInfo) -> None:
        """
        检查列表、详情、权益人、委托记录标签展示是否正确
        :param login: 登录对象
        :param proSearch: 房源查询对象
        :param proDetail: 房源详情对象
        :param property_efftive_no: 房源编号
        :return:
        """
        property_efftive_no = "TWS2026053000003"
        assertEntustName = 'VIP委托'
        with allure.step("1.经纪人打开我的房源"):
            agentLoginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            proSearch.select_property_byNo(property_efftive_no, "买卖")

        with allure.step("2.房源列表标签检查"):
            listLables = proSearch.select_entrust_property(agentLoginPage, property_efftive_no, assertEntustName)
            assert listLables.is_visible()

        with allure.step("3.房源详情顶部房源标签"):
            newPage = proSearch.choice_first_property()
            topTitles = proDetail.property_top_title(newPage, assertEntustName)
            assert topTitles.is_visible()

        with allure.step("4.打开权益人Tab，检查委托权益"):  # 租赁无权益人
            profitName = proDetail.property_profit_tab(newPage, "VIP委托")
            assert proEmployee.agentName in profitName

        with allure.step("5.委托记录Tab,检查委托记录"):
            entrustInfo = proDetail.property_entrust_tab(newPage, assertEntustName)
            assert entrustInfo.is_visible()

        with allure.step("6.经纪人关闭业务操作窗口"):
            login.close_page(newPage)
            login.logout_agent(proEmployee.agentName, agentLoginPage)


if __name__ == '__main__':
    pytest.main([])
