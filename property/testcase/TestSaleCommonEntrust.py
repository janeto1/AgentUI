# -*- coding: utf-8 -*-
# Author：ruanyf1
# Date ：2024/6/15 22:15
import allure
import pytest

from setting import *
from utils.BaseTool import file_path
from utils.YamlParse import YamlParse as yp

"""
上架二手房源+挂牌委托
"""


@allure.feature("二手房源挂牌委托")
@pytest.mark.usefixtures("page", "login", "proSearch", "proDetail", "proEntrust", "flow", "property_efftive_no")
class TestSaleCommonEntrust:
    @pytest.fixture(scope="class",
                    params=yp.read_yaml(file_path('property', 'data', 'DataCommonEntrust.yaml'), 'commonEntrust'))
    def caseData(self, request):
        """
        加载yaml测试数据
        :param request:
        :return:
        """
        return request.param

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源-经纪人发起挂牌委托-打印空白协议")
    @pytest.mark.run(order=1)
    def test_common_entrust(self, caseData, login, proSearch, proDetail, proEntrust, flow, property_efftive_no) -> None:
        """
        经纪人发起挂牌委托
        :param caseData: 测试数据
        :param login: 登录对象
        :param proSearch: 房源查询对象
        :param proDetail: 房源详情对象
        :param proEntrust: 委托流程对象
        :param flow: 工作流对象
        :param property_efftive_no: 房源编号
        :return:
        """
        # property_efftive_no = 'TWS2024101900021'
        agentLoginPage = login.agent_login(AGENT_ACCT, AGENT_PWD, AGENT_ENV_URL)
        # 附件图片
        image_path = file_path('property', 'data', 'upload.png')
        proSearch.click_property_title('房源管理')
        proSearch.select_my_property()
        with allure.step("经纪人根据房源编号搜索，选择第一套房源"):
            proSearch.select_property_byNo(property_efftive_no)
            newPage = proSearch.choice_first_property()
        with allure.step("经纪人点击房源委托，选择挂牌委托"):
            proEntrust.select_common_entrust(newPage, '申请挂牌委托')
            makePage = proEntrust.choice_common_blank_entrust(newPage)
        with allure.step("经纪人发起挂牌委托流程"):
            proEntrust.start_common_entrust_flow(makePage)
            proEntrust.common_entrust_house(makePage)
            proEntrust.common_entrust_certificate(makePage, caseData)
            proEntrust.common_entrust(makePage)
            proEntrust.common_entrust_upload(makePage, image_path)
        with allure.step("经纪人关闭业务操作窗口"):
            login.logout_agent(AGENT_NAME, newPage)
        with allure.step("店长审批挂牌委托流程"):
            shopLoginPage = login.agent_login(AGENT_SHOP_ACCT, AGENT_SHOP_PWD, AGENT_ENV_URL)
            shopPage = flow.home_position()
            flowDetailPage = flow.search_todo_flow_common(shopPage, AGENT_NAME, property_efftive_no)
            flow.submit_common_entrust(flowDetailPage, '店长')
        with allure.step("关闭业务操作窗口"):
            login.logout_agent(AGENT_SHOP_NAME, shopPage)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("挂牌委托数据检查")
    @pytest.mark.run(order=2)
    def test_check_common_entrust(self, caseData, page, login, proSearch, proDetail, property_efftive_no) -> None:
        """
        检查列表、详情、权益人、委托记录标签展示是否正确
        :param login: 登录对象
        :param proSearch: 房源查询对象
        :param proDetail: 房源详情对象
        :param property_efftive_no: 房源编号
        :return:
        """
        # property_efftive_no = 'TWS2024101900025'
        agentLoginPage = login.agent_login(AGENT_ACCT, AGENT_PWD, AGENT_ENV_URL)
        proSearch.click_property_title('房源管理')
        proSearch.select_property_list(index=0, menu_name='我的房源')
        assertEntustName = caseData['assertEntustName']
        with allure.step("经纪人检查列表标签"):
            listLables = proSearch.select_entrust_property(page, property_efftive_no, assertEntustName)
            assert listLables.is_visible()
        with allure.step("经纪人房源详情，检查顶部房源标签"):
            newPage = proSearch.choice_first_property()
            topTitles = proDetail.property_top_title(newPage, assertEntustName)
            assert topTitles.is_visible()
        with allure.step("经纪人房源详情，打开权益人Tab，检查委托权益"):
            profitName = proDetail.property_profit_tab(newPage)
            assert AGENT_NAME in profitName
        with allure.step("经纪人房源详情，打开委托记录Tab,检查委托记录"):
            entrustInfo = proDetail.property_entrust_tab(newPage, assertEntustName)
            assert entrustInfo.is_visible()
        with allure.step("经纪人关闭业务操作窗口"):
            login.close_page(newPage)
            login.logout_agent(AGENT_NAME, agentLoginPage)


if __name__ == '__main__':
    pytest.main([])
