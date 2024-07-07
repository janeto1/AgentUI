# -*- coding: utf-8 -*-
# @Time : 2024/6/12 14:28
# @Author : ruanyf1
import os
import allure
import pytest
from playwright.sync_api import expect

from login.page.Login import Login
from property.page.PropertyDetail import PropertyDetail
from property.page.PropertySearch import PropertySearch
from property.page.WorkFlow import WorkFlow
from utils.YamlParse import YamlParse as yp
from setting import AGENT_ENV_URL
from utils.ReMatch import match_value
from property.page.parseApi import parse_property_search

"""
房源基于验真相关操作：上架二手房源+房源验真+房源手动核验+钥匙管理+带看
"""

currentDir = os.path.dirname(os.path.abspath(__file__))
siblingDir = os.path.join(currentDir, "..")
casePath = os.path.join(siblingDir, "data", "DataSaleProperty.yaml")
entrustFilePath = os.path.join(siblingDir, "data", "upload.png")


@allure.feature("二手房源流程验证")
class TestSaleProperty:
    @pytest.fixture(scope="class")
    def page(self, browser_chrome) -> None:
        """
        初始化页面对象
        :param browser_chrome:
        :return:
        """
        context = browser_chrome.new_context(ignore_https_errors=True)
        page = context.new_page()
        yield page
        page.close()
        context.close()

    @pytest.fixture(scope="class")
    def login(self, page):
        """
        初始化等绿对象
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
        初始化房源搜搜对象
        :param page:
        :return:
        """
        return PropertySearch(page)

    @pytest.fixture(scope="class")
    def flow(self, page):
        """
        初始化流程方法
        :param page:
        :return:
        """
        return WorkFlow(page)

    @pytest.fixture(scope="class", params=yp.read_yaml(casePath, 'saleProperty'))
    def caseData(self, request):
        """
        加载yaml测试数据
        :param request:
        :return:
        """
        return request.param

    @pytest.fixture(scope="moudle")
    def propertyEffectiveNo(self, ):
        """
        房源编号（用于上架后回写，其他case公用）
        :return:
        """
        value = None
        yield value

    @pytest.mark.skip
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人上架二手房源")
    @pytest.mark.run(order=1)
    def test_upshelf_property(self, login, proDetail, proSearch, flow, caseData, propertyEffectiveNo):
        """
        上架二手房源
        :param login: 登录
        :param proDetail: 房源详情
        :param proSearch: 房源搜索
        :param caseData:测试数据
        :param flow:流程
        :return:
        """

        with allure.step("打开二手无效房源"):
            login.agent_login_resbility(caseData['agent'], caseData['agentPwd'], AGENT_ENV_URL)
            proSearch.click_property_title('房源管理')
        with allure.step("选择第一套房源，完善号码信息"):
            proSearch.select_all_property(0)
            proSearch.select_invalid_property()
            newPage = proSearch.choice_first_property()
            proDetail.property_phone_manage(newPage, caseData['phone'])
        with allure.step("从接口获取室号、楼盘名称"):
            currUrl = login.get_curr_url(newPage)
            pattern = r'roomNo=(R[0-9]+)'
            roomNo = match_value(pattern, currUrl)
            headers = login.api_headers(newPage, 'agent')
            estateName = (proDetail.api_scan_detail(newPage, headers, roomNo)).get('estateName')
        with allure.step("填写上架房源信息并提交流程"):
            upShelfPage = proDetail.sale_property_upshelf('出售上架', newPage)
            proDetail.submit_property_upshelf('sale', upShelfPage)
            login.logout_agent(newPage)
        with allure.step("店长审批上架二手房源"):
            login.shop_login_resbility(caseData['shop'], caseData['shopPwd'], AGENT_ENV_URL)
            shopPage = flow.home_position()
            flowDetailPage = flow.search_todo_flow_common(shopPage, caseData['flowApply'], estateName)
            propertyList = flow.submit_flow_upshelf(newpage=flowDetailPage, headers=headers, roomNo=roomNo)
            pro = parse_property_search(propertyList.json()['data']['records'][0])
            propertyEffectiveNo = pro.propertyEffectiveNo
            assert roomNo in propertyList.text()  # 断言新增房源成功
            login.logout_agent(shopPage)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源验真")
    @pytest.mark.run(order=1)
    def test_check_verify(self, login, proDetail, proSearch, flow, caseData):
        """
        二手房源验真
        :param login:
        :param proDetail:
        :param proSearch:
        :param flow:
        :param caseData:
        :return:
        """
        with allure.step("通过新增房源编号搜索房源"):
            login.agent_login_resbility(caseData['agent'], caseData['agentPwd'], AGENT_ENV_URL)
            proSearch.select_property_byNo('TWS2024061300011')
            newPage = proSearch.choice_first_property()
        with allure.step("房源详情进行验真，断言验证成功"):
            headers = login.api_headers(newPage, 'agent')
            loc = proDetail.property_verify(newPage, headers, 'TWS2024061300011')
            expect(loc).to_contain_text("短信验真成功")
            login.close_page(newPage)
        with allure.step("列表房源验真标签，并断言列表一定包含验真房源"):
            locVerify = proSearch.select_property_isVerify('TWS2024061300011')
            expect(locVerify).to_contain_text('TWS2024061300011')

    @pytest.mark.skip
    def test_vr_picture(self, ):
        """
        房源实勘
        :return:
        """

    @pytest.mark.skip
    def test_publish_network(self, ):
        """
        房源发布外网
        :return:
        """

    @pytest.mark.skip
    def test_verification(self, ):
        """
        房源手动核验
        :return:
        """

    @pytest.mark.skip
    def test_key_entrust(self, ):
        """
        房源钥匙委托
        :return:
        """


if __name__ == '__main__':
    pytest.main([])
