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
@pytest.mark.usefixtures("page",
                         "login",
                         "proSearch",
                         "proDetail",
                         "proFlow",
                         "homePage",
                         "property_efftive_no",
                         "employees")
@pytest.mark.parametrize("employees",
                         [{"empAcct": PC_AGENT_ACCT, "empPwd": PC_AGENT_PWD, "empNo": PC_AGENT_NO}],
                         indirect=True)
class TestSaleVipEntrust:
    @pytest.fixture(scope="class",
                    params=yp.read_yaml(file_path('property', 'data', 'DataSaleVipEntrust.yaml'), 'VIPEntrust'))
    def caseData(self, request):
        """
        加载yaml测试数据
        :param request:
        :return:
        """
        return request.param

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源-经纪人发起VIP委托-打印空白协议")
    @pytest.mark.run(order=1)
    def test_vip_entrust(self,
                         caseData,
                         login,
                         proSearch,
                         proDetail,
                         proFlow,
                         homePage,
                         property_efftive_no,
                         employees: AgentInfo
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
        # property_efftive_no = "TWS2025082700003"
        login.agent_login(employees.agentAcct, employees.agentPwd, HOME_ENV_URL)
        with allure.step("1.经纪人根据房源编号搜索，选择第一套房源"):
            proSearch.select_property_byNo(property_efftive_no, "买卖")
            newPage = proSearch.choice_first_property()

        with allure.step("2.经纪人点击房源委托，选择VIP委托"):
            proDetail.select_entrust_type(newPage, '申请VIP委托')
            makePage = proFlow.flow_common_blank_entrust(newPage)

        with allure.step("3.经纪人发起VIP委托流程"):
            proFlow.flow_common_entrust_flow(makePage, "买卖")
            proFlow.flow_vip_entrust_house(makePage)
            proFlow.flow_vip_entrust_certificate(makePage, "买卖", caseData)
            proFlow.flow_vip_entrust(makePage, caseData)
            proFlow.flow_vip_sign(makePage)
            proFlow.flow_vip_entrust_upload(makePage, image_path)
            login.logout_agent(employees.agentName, newPage)
            login.close_page(newPage)

        with allure.step("5.店长审批VIP委托流程"):
            shopPage = login.agent_login(employees.shopAcct, employees.shopPwd, HOME_ENV_URL)
            homePage.home_pop_close(shopPage)
            flowSearchPage = homePage.open_flow_center(shopPage, "待我处理")
            flowAuditPage = proFlow.flow_center(flowSearchPage, flow_type="房客源流程", key_word="VIP委托申请")
            proFlow.flow_center_audit_base(flowAuditPage, "店长")
            login.close_page(flowSearchPage)
            login.logout_agent(employees.shopName, shopPage)

        with allure.step("7.总监审核"):
            ZJLoginPage = login.agent_login(employees.zjAcct, employees.zjPwd, HOME_ENV_URL)
            homePage.manager_home_pop_close(ZJLoginPage)
            proFlow.flow_center_mananger(ZJLoginPage)
            flowAuditPage = proFlow.flow_center(ZJLoginPage, flow_type="房客源流程", key_word="VIP委托申请")
            proFlow.flow_center_audit_manager(flowAuditPage, "总监")
            login.logout_manager(employees.zjName, ZJLoginPage)

        with allure.step("8.副总审核"):
            FZLoginPage = login.agent_login(employees.fzAcct, employees.fzPwd, HOME_ENV_URL)
            homePage.manager_home_pop_close(FZLoginPage)
            proFlow.flow_center_mananger(FZLoginPage)
            flowAuditPage = proFlow.flow_center(FZLoginPage, flow_type="房客源流程", key_word="VIP委托申请")
            proFlow.flow_center_audit_manager(flowAuditPage, "副总")
            login.logout_manager(employees.fzName, FZLoginPage)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("VIP委托数据检查")
    @pytest.mark.run(order=2)
    def test_check_vip_entrust(self,
                               caseData,
                               login,
                               proSearch,
                               proDetail,
                               property_efftive_no,
                               employees: AgentInfo) -> None:
        """
        检查列表、详情、权益人、委托记录标签展示是否正确
        :param login: 登录对象
        :param proSearch: 房源查询对象
        :param proDetail: 房源详情对象
        :param property_efftive_no: 房源编号
        :return:
        """
        assertEntustName = 'VIP委托'
        with allure.step("1.经纪人打开我的房源"):
            agentLoginPage = login.agent_login(employees.agentAcct, employees.agentPwd, HOME_ENV_URL)
            proSearch.select_property_byNo(property_efftive_no, "买卖")

        with allure.step("2.房源列表标签检查"):
            listLables = proSearch.select_entrust_property(agentLoginPage, property_efftive_no, assertEntustName)
            assert listLables.is_visible()

        with allure.step("3.房源详情顶部房源标签"):
            newPage = proSearch.choice_first_property()
            topTitles = proDetail.property_top_title(newPage, assertEntustName)
            assert topTitles.is_visible()

        with allure.step("4.打开权益人Tab，检查委托权益"):  # 租赁无权益人
            profitName = proDetail.property_profit_tab(newPage)
            assert employees.agentName in profitName

        with allure.step("5.委托记录Tab,检查委托记录"):
            entrustInfo = proDetail.property_entrust_tab(newPage, assertEntustName)
            assert entrustInfo.is_visible()

        with allure.step("6.经纪人关闭业务操作窗口"):
            login.close_page(newPage)
            login.logout_agent(employees.agentName, agentLoginPage)


if __name__ == '__main__':
    pytest.main([])
