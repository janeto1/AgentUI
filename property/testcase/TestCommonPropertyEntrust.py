# -*- coding: utf-8 -*-
# @Time : 2024/5/14 11:20
# @Author : ruanyf1
import os

import allure
import pytest
from login.page.Login import Login
from property.page.PropertyDetail import PropertyDetail
from property.page.PropertySearch import PropertySearch
from property.page.PropertyEntrust import PropertyEntrust
from property.page.WorkFlow import WorkFlow
from setting import AGENT_ENV_URL
from utils.YamlParse import YamlParse as yp

current_dir = os.path.dirname(os.path.abspath(__file__))
sibling_dir = os.path.join(current_dir, "..")
case_path = os.path.join(sibling_dir, "data", "DataCommonEntrust.yaml")
file_path = os.path.join(sibling_dir, "data", "upload.png")


@allure.feature("二手房源挂牌委托")
class TestCommonPropertyEntrust:
    @pytest.fixture(scope="class")
    def page(self, browser_chrome) -> None:
        context = browser_chrome.new_context()
        page = context.new_page()
        yield page
        page.close()
        context.close()

    @pytest.fixture(scope="class")
    def login(self, page):
        return Login(page)

    @pytest.fixture(scope="class")
    def proDetail(self, page):
        return PropertyDetail(page)

    @pytest.fixture(scope="class")
    def proSearch(self, page):
        return PropertySearch(page)

    @pytest.fixture(scope="class")
    def proEntrust(self, page):
        return PropertyEntrust(page)

    @pytest.fixture(scope="class")
    def todoFlow(self, page):
        return WorkFlow(page)

    @pytest.fixture(scope="class", params=yp.read_yaml(case_path, 'commonEntrust'))
    def caseData(self, request):
        """
        加载yaml测试数据
        :param request:
        :return:
        """
        return request.param

    @pytest.mark.skip
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源-已存在委托记录-经纪人重新制作流程-打印空白协议")
    @pytest.mark.run(order=1)
    def test_reset_common_entrust(self, caseData, login, proSearch, proDetail, proEntrust) -> None:
        """
        已存在挂牌委托并进行重新制作
        :param login: 登录
        :param proSearch: 房源查询
        :param proDetail: 房源详情
        :param proEntrust: 委托流程
        :return:
        """
        login.agent_login_resbility(caseData['agent'], caseData['agentPwd'], AGENT_ENV_URL)
        proSearch.click_property_title('房源管理')
        proSearch.select_my_property()
        with allure.step("我的房源列表，选择第一套房源"):
            newPage = proSearch.choice_first_property()
        with allure.step("已存委托记录，进行重新制作"):
            makePage = proEntrust.reset_common_entrust(newPage)
        with allure.step("发起一般委托流程"):
            proEntrust.start_common_entrust_flow(makePage)
            proEntrust.common_entrust_house(makePage)
            proEntrust.common_entrust_certificate(makePage)
            proEntrust.common_entrust(makePage)
            proEntrust.common_entrust_upload(makePage, file_path)
        with allure.step("关闭业务操作窗口"):
            login.close_page(newPage)
            login.close_page(makePage)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源-经纪人发起挂牌委托-打印空白协议")
    @pytest.mark.run(order=1)
    def test_start_common_entrust(self, caseData, login, proSearch, proDetail, proEntrust) -> None:
        """
        经纪人发起挂牌委托
        :param login: 登录
        :param proSearch: 房源查询
        :param proDetail: 房源详情
        :param proEntrust: 委托流程
        :return:
        """
        login.agent_login_resbility(caseData['agent'], caseData['agentPwd'], AGENT_ENV_URL)
        proSearch.click_property_title('房源管理')
        proSearch.select_my_property()
        with allure.step("我的房源列表，选择第一套房源"):
            proSearch.select_noEntrust_property()
            newPage = proSearch.choice_first_property()
        with allure.step("点击房源委托，选择挂牌委托"):
            proEntrust.select_common_entrust(newPage)
            makePage = proEntrust.choice_common_blank_entrust(newPage)
        with allure.step("发起一般委托流程"):
            proEntrust.start_common_entrust_flow(makePage)
            proEntrust.common_entrust_house(makePage)
            proEntrust.common_entrust_certificate(makePage)
            proEntrust.common_entrust(makePage)
            proEntrust.common_entrust_upload(makePage, file_path)
        with allure.step("关闭业务操作窗口"):
            login.close_page(newPage)
            login.close_page(makePage)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源-店长审核挂牌委托")
    @pytest.mark.run(order=2)
    @pytest.mark.depends_on("test_start_common_entrust")
    def test_print_blank_entrust(self, login, caseData, proSearch, proDetail, todoFlow) -> None:
        """
        店长审核待处理委托流程
        :param login:
        :param caseData:
        :param proSearch:
        :param proDetail:
        :param todoFlow:
        :return:
        """
        with allure.step("店长审批挂牌委托流程"):
            login.shop_login_resbility(caseData['shop'], caseData['shopPwd'], AGENT_ENV_URL)
            shopPage = todoFlow.home_position()
            flowDetailPage = todoFlow.search_todo_flow_common(shopPage, caseData['flowApply'], caseData['flowSummary'])
            todoFlow.submit_common_entrust(flowDetailPage)
        with allure.step("关闭业务操作窗口"):
            login.close_page(flowDetailPage)


if __name__ == '__main__':
    pytest.main([])
