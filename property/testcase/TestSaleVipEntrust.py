# -*- coding: utf-8 -*-
# Author：ruanyf1
# Date ：2024/6/15 22:15
import allure
import pytest
from property.testcase.CommonCase import upshelf_property
from login.page.Login import Login
from property.page.PropertyDetail import PropertyDetail
from property.page.PropertySearch import PropertySearch
from property.page.PropertyEntrust import PropertyEntrust
from property.page.WorkFlow import WorkFlow
from setting import AGENT_ENV_URL, MANAGER_ENV_URL
from utils.BaseTool import file_path
from utils.YamlParse import YamlParse as yp

"""
上架二手房源+VIP委托
"""


@allure.feature("二手房源VIP委托")
class TestSaleVipEntrust:
    @pytest.fixture(scope="class")
    def page(self, browser_chrome) -> None:
        """
        初始化页面对象
        :param browser_chrome:
        :return:
        """
        context = browser_chrome.new_context()
        page = context.new_page()
        yield page
        page.close()
        context.close()

    @pytest.fixture(scope="class")
    def login(self, page):
        """
        初始化登录对象
        :param page:
        :return:
        """
        return Login(page)

    @pytest.fixture(scope="class")
    def proDetail(self, page):
        """
        初始化房源详情对象
        :param page:
        :return:
        """
        return PropertyDetail(page)

    @pytest.fixture(scope="class")
    def proSearch(self, page):
        """
        初始化房源搜索对象
        :param page:
        :return:
        """
        return PropertySearch(page)

    @pytest.fixture(scope="class")
    def proEntrust(self, page):
        """
        初始化委托对象
        :param page:
        :return:
        """
        return PropertyEntrust(page)

    @pytest.fixture(scope="class")
    def flow(self, page):
        """
        初始化流程方法
        :param page:
        :return:
        """
        return WorkFlow(page)

    @pytest.fixture(scope="class",
                    params=yp.read_yaml(file_path('property', 'data', 'DataSaleVipEntrust.yaml'), 'VIPEntrust'))
    def caseData(self, request):
        """
        加载yaml测试数据
        :param request:
        :return:
        """
        return request.param

    @pytest.mark.skip
    @pytest.fixture(scope='class')
    def initialize_property(self, login, proDetail, proSearch, flow, caseData):
        """
        上架二手房源
        :param login: 登录
        :param proDetail: 房源详情
        :param proSearch: 房源搜索
        :param flow: 流程处理
        :param caseData: 测试数据
        :return:
        """
        propertyEffectiveNo = upshelf_property(login, proDetail, proSearch, flow, caseData)
        yield propertyEffectiveNo

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源-经纪人发起VIP委托-打印空白协议")
    @pytest.mark.run(order=2)
    def test_vip_entrust(self, caseData, login, proSearch, proDetail, proEntrust, flow, initialize_property
                         ) -> None:
        """
        经纪人发起挂牌委托
        :param login: 登录
        :param proSearch: 房源查询
        :param proDetail: 房源详情
        :param proEntrust: 委托流程
        :return:
        """
        # testno = 'TWS2024070700010'
        login.agent_login_resbility(caseData['agent'], caseData['agentPwd'], AGENT_ENV_URL)
        # 附件图片
        image_path = file_path('property', 'data', 'upload.png')
        proSearch.click_property_title('房源管理')
        proSearch.select_my_property()
        with allure.step("我的房源列表，根据房源编号搜索，选择第一套房源"):
            # proSearch.select_property_byNo(testno)
            proSearch.select_property_byNo(initialize_property)
            newPage = proSearch.choice_first_property()
        with allure.step("点击房源委托，选择VIP委托"):
            proEntrust.select_common_entrust(newPage, '申请VIP委托')
            makePage = proEntrust.choice_common_blank_entrust(newPage)
        with allure.step("发起挂牌委托流程"):
            proEntrust.start_common_entrust_flow(makePage)
            proEntrust.vip_entrust_house(makePage)
            proEntrust.common_entrust_certificate(makePage, caseData)
            proEntrust.vip_entrust(makePage)
            proEntrust.vip_sign(makePage)
            proEntrust.vip_entrust_upload(makePage, image_path)
        with allure.step("关闭业务操作窗口"):
            login.close_page(newPage)
            login.close_page(makePage)
        with allure.step("店长审批VIP委托流程"):
            login.shop_login_resbility(caseData['shop'], caseData['shopPwd'], AGENT_ENV_URL)
            shopPage = flow.home_position()
            flowDetailPage = flow.search_todo_flow_common(shopPage, caseData['flowApply'], initialize_property)
            flow.submit_common_entrust(flowDetailPage, '店长')
        with allure.step("关闭经纪人空间流程操作窗口"):
            login.close_page(shopPage)
        with allure.step("业管登录管理后台审批VIP流程"):
            login.manager_login(caseData['yg'], caseData['ygPwd'], MANAGER_ENV_URL)
            mgFlowDetailPage = flow.manager_flow_center(initialize_property)
            flow.manager_submit_entrust(mgFlowDetailPage, '业管VIP')


if __name__ == '__main__':
    pytest.main([])
