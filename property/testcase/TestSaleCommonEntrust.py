# -*- coding: utf-8 -*-
# Author：ruanyf1
# Date ：2024/6/15
import allure
import pytest

from login.page.model import AgentInfo
from setting import *
from utils.BaseTool import file_path
from utils.YamlParse import YamlParse as yp

"""
上架二手房源+挂牌委托+房源下架
"""

# 附件图片
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("二手房源挂牌委托")
class TestSaleCommonEntrust:
    @pytest.fixture(scope="class")
    def caseData(self, ):
        """
        加载yaml测试数据
        :return:
        """
        data = yp.read_yaml(file_path('property', 'data', 'DataCommonEntrust.yaml'), 'commonEntrust')
        return data[0]

    @pytest.mark.P1
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源-经纪人发起挂牌委托-打印空白协议")
    @pytest.mark.run(order=1)
    def test_common_entrust(self,
                            caseData,
                            login,
                            homePage,
                            proSearch,
                            proDetail,
                            proFlow,
                            property_efftive_no,
                            proEmployee: AgentInfo
                            ) -> None:
        """
        经纪人发起挂牌委托
        :param caseData: 测试数据
        :param login: 登录
        :param homePage: 首页
        :param proSearch: 房源搜索
        :param proDetail: 房源详情
        :param proEntrust: 房源委托
        :param proFlow: 房源流程
        :param property_efftive_no: 房源编号
        :return:
        """

        # property_efftive_no = 'TWS2025090100004'

        with allure.step("1.经纪人根据房源编号搜索，选择第一套房源"):
            login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, HOME_ENV_URL)
            proSearch.select_property_byNo(property_efftive_no, "买卖")
            newPage = proSearch.choice_first_property()

        with allure.step("2.经纪人点击房源委托，选择挂牌委托"):
            proDetail.select_entrust_type(newPage, '申请挂牌委托')
            makePage = proFlow.flow_common_blank_entrust(newPage)
            proFlow.flow_common_entrust_flow(makePage, "买卖")

        with allure.step("3.经纪人发起挂牌委托流程"):
            proFlow.flow_common_entrust_house(makePage)
            proFlow.flow_common_entrust_certificate(makePage, "买卖", caseData)
            proFlow.flow_common_info_entrust(makePage, caseData)
            proFlow.flow_common_entrust_upload(makePage, image_path)
            login.logout_agent(proEmployee.agentName, newPage)
            login.close_page(newPage)

        with allure.step("4.店长审批挂牌委托流程"):
            shopPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, HOME_ENV_URL)
            homePage.home_pop_close(shopPage)
            flowSearchPage = homePage.open_flow_center(shopPage, "待我处理")
            flowAuditPage = proFlow.flow_center(flowSearchPage, flow_type="房客源流程", key_word="挂牌委托申请")
            proFlow.flow_center_audit_base(newPage=flowAuditPage, role="店长", key_word="买卖挂牌委托申请")

        with allure.step("关闭业务操作窗口"):
            login.close_page(flowSearchPage)
            login.logout_agent(proEmployee.shopName, shopPage)

    @pytest.mark.P1
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("挂牌委托数据检查")
    @pytest.mark.run(order=2)
    def test_check_common_entrust(self,
                                  login,
                                  proSearch,
                                  proDetail,
                                  property_efftive_no,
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
        # property_efftive_no = 'TWS2025090100004'
        assertEntustName = '挂牌委托'
        with allure.step("1.经纪人打开我的房源"):
            agentLoginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, HOME_ENV_URL)
            proSearch.select_property_byNo(property_efftive_no, "买卖")

        with allure.step("2.房源列表标签检查"):
            listLables = proSearch.select_entrust_property(agentLoginPage, property_efftive_no, assertEntustName)
            assert listLables.is_visible()

        with allure.step("3.房源详情顶部房源标签"):
            newPage = proSearch.choice_first_property()
            topTitles = proDetail.property_top_title(newPage, assertEntustName)
            assert topTitles.is_visible()

        with allure.step("4.打开权益人Tab，检查委托权益"):
            profitName = proDetail.property_profit_tab(newPage)
            assert proEmployee.agentName in profitName

        with allure.step("5.委托记录Tab,检查委托记录"):
            entrustInfo = proDetail.property_entrust_tab(newPage, assertEntustName)
            assert entrustInfo.is_visible()

        with allure.step("6.经纪人关闭业务操作窗口"):
            login.close_page(newPage)
            login.logout_agent(proEmployee.agentName, agentLoginPage)

    @pytest.mark.P1
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房房源下架")
    @pytest.mark.run(order=3)
    def test_common_entrust_down(self,
                                 caseData,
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
        # property_efftive_no = 'TWS2025083100006'
        with allure.step("1.查询下架房源"):
            agentLoginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, HOME_ENV_URL)
            proSearch.select_property_byNo(property_efftive_no, "买卖")
            newPage = proSearch.choice_first_property()
            downPage = proDetail.property_upshelf_down(newPage)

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


if __name__ == '__main__':
    pytest.main([])
