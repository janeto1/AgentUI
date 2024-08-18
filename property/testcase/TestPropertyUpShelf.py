# -*- coding: utf-8 -*-
# @Time : 2024/4/16 15:46
# @Author : ruanyf1
import os
import time

import allure
import pytest
from login.page.Login import Login
from property.page.PropertyDetail import PropertyDetail
from property.page.PropertySearch import PropertySearch
from property.page.ServerApi import ServerApi
from property.page.WorkFlow import WorkFlow
from utils.ReMatch import match_value
from utils.YamlParse import YamlParse as yp
from setting import AGENT_ENV_URL

current_dir = os.path.dirname(os.path.abspath(__file__))
sibling_dir = os.path.join(current_dir, "..")
case_path = os.path.join(sibling_dir, "data", "DataPropertyUpShelf.yaml")

"""
房源上架
"""


@allure.feature("房源上架")
class TestPropertyUpShelf:

    @pytest.fixture(scope="class")
    def page(self, browser_chrome) -> None:
        """
        初始化页面对象
        :param browser_chrome:
        :return:
        """
        context = browser_chrome.new_context(no_viewport=True)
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
    def flow(self, page):
        """
        初始化流程方法
        :param page:
        :return:
        """
        return WorkFlow(page)

    @pytest.fixture(scope="class", params=yp.read_yaml(case_path, 'propertyUpShelf'))
    def caseData(self, request):
        """
        加载yaml测试数据
        :param request:
        :return:
        """
        return request.param

    def test_upshelf_property(login, proDetail, proSearch, flow, caseData):
        """
        上架二手房源
        :param login: 登录
        :param proDetail: 房源详情
        :param proSearch: 房源搜索
        :param caseData:测试数据
        :param flow:流
        :param propertyEffectiveNo:房源编号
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
            estateName = (proDetail.api_scan_detail(headers, roomNo)).get('estateName')
        with allure.step("填写上架房源信息并提交流程"):
            upShelfPage = proDetail.sale_property_upshelf('出售上架', newPage)
            proDetail.submit_property_upshelf('sale', upShelfPage)
            login.logout_agent(newPage)
        with allure.step("店长审批上架二手房源"):
            login.shop_login_resbility(caseData['shop'], caseData['shopPwd'], AGENT_ENV_URL)
            shopPage = flow.home_position()
            headers = login.api_headers(shopPage, 'agent')
            flowDetailPage = flow.search_todo_flow_common(shopPage, caseData['flowApply'], estateName)
            flow.submit_flow_upshelf(newPage=flowDetailPage)
            time.sleep(10)  # 等待数据回写至ES
            propertyList = proSearch.api_property_search(headers=headers, roomNo=roomNo)
            records = propertyList['data']['records']
            assert len(records) == 1  # 断言新增房源成功
            propertyEffectiveNo = records[0]['propertyEffectiveNo']
            print(f"成功打印房源编号{propertyEffectiveNo}")
            login.logout_agent(shopPage)
            return propertyEffectiveNo

    # @pytest.mark.skip
    # @allure.severity(allure.severity_level.BLOCKER)
    # @allure.story("经纪人上架划盘内+无号码+无效二手房源")
    # @pytest.mark.run(order=1)
    # def test_sale_Upshelf(self, login, case_data, property_search, property_detail, flow) -> None:
    #     """
    #     上架二手房源
    #     :param login: 登录
    #     :param property_detail: 房源详情
    #     :param property_search: 房源搜索
    #     :param case_data:测试数据
    #     :param flow:流程
    #     :return:
    #     """
    #     api = ServerApi()
    #     with allure.step("打开二手无效房源"):
    #         login.agent_login_resbility(case_data['agent'], case_data['agentPwd'], AGENT_ENV_URL)
    #         property_search.click_property_title('房源管理')
    #     with allure.step("选择第一套房源，完善号码信息"):
    #         property_search.select_all_property(0)
    #         property_search.select_invalid_property()
    #         newPage = property_search.choice_first_property()
    #         currUrl = login.get_curr_url(newPage)
    #         pattern = r'roomNo=(R[0-9]+)'
    #         roomNo = match_value(pattern, currUrl)
    #         property_detail.property_phone_manage(newPage, case_data['phone'])
    #     with allure.step("填写上架房源信息并提交流程"):
    #         upShelfPage = property_detail.sale_property_upshelf('出售上架', newPage)
    #         property_detail.submit_property_upshelf('sale', upShelfPage)
    #         login.logout_agent(newPage)
    #     with allure.step("店长审批上架二手房源"):
    #         login.shop_login_resbility(case_data['shop'], case_data['shopPwd'], AGENT_ENV_URL)
    #         shopPage = flow.home_position()
    #         headers = login.api_headers(shopPage, 'agent')
    #         scanDetail = api.property_scan_detail(headers=headers, roomNo=roomNo)
    #         estateName = scanDetail.get('data').get('estateName')
    #         flowDetailPage = flow.search_todo_flow_common(shopPage, case_data['flowApply'], estateName)
    #         propertyList = flow.submit_flow_upshelf(newpage=flowDetailPage, headers=headers, roomNo=roomNo)
    #         assert roomNo in propertyList.text()  # 断言新增房源成功
    #         login.logout_agent(shopPage)
    #
    # @allure.severity(allure.severity_level.BLOCKER)
    # @allure.story("经纪人上架划盘内+无号码+无效租赁房源")
    # @pytest.mark.run(order=2)
    # def test_rent_Upshelf(self, login, case_data, property_search, property_detail, flow) -> None:
    #     api = ServerApi()
    #     with allure.step("打开租赁无效房源"):
    #         login.agent_login_resbility(case_data['agent'], case_data['agentPwd'], AGENT_ENV_URL)
    #         property_search.click_property_title('房源管理')
    #         property_search.click_property_title('租赁房源')
    #     with allure.step("选择第一套房源，完善号码信息"):
    #         property_search.select_all_property(1)
    #         property_search.select_invalid_property()
    #         newPage = property_search.choice_first_property()
    #         currUrl = login.get_curr_url(newPage)
    #         pattern = r'roomNo=(R[0-9]+)'
    #         roomNo = match_value(pattern, currUrl)
    #         property_detail.property_phone_manage(newPage, case_data['phone'])
    #     with allure.step("填写上架房源信息并提交流程"):
    #         upShelfPage = property_detail.sale_property_upshelf('出租上架', newPage)
    #         property_detail.submit_property_upshelf('rent', upShelfPage)
    #         login.logout_agent(newPage)
    #     with allure.step("店长审批上架租赁房源"):
    #         login.shop_login_resbility(case_data['shop'], case_data['shopPwd'], AGENT_ENV_URL)
    #         shopPage = flow.home_position()
    #         headers = login.api_headers(shopPage, 'agent')
    #         flowDetailPage = flow.search_todo_flow_common(shopPage, case_data['flowApply'], case_data['flowSummary'])
    #         propertyList = flow.submit_flow_upshelf(newpage=flowDetailPage, headers=headers, roomNo=roomNo)
    #         assert roomNo in propertyList.text()  # 断言新增房源成功
    #         login.logout_agent(shopPage)
    #
    # @pytest.mark.skip
    # @allure.severity(allure.severity_level.BLOCKER)
    # @allure.story("店长审批上架二手房源")
    # @pytest.mark.run(order=2)
    # def test_sale_Upshelf_audit(self, login, caseData, todoFlow) -> None:
    #     with allure.step("店长审批房源上架流程"):
    #         login.shop_login_resbility(caseData['shop'], caseData['shopPwd'], AGENT_ENV_URL)
    #         shopPage = todoFlow.home_position()
    #         flowDetailPage = todoFlow.search_todo_flow_common(shopPage, caseData['flowApply'], caseData['flowSummary'])
    #         todoFlow.submit_flow_upshelf(flowDetailPage)
    #         todoFlow.close_flow_page(flowDetailPage)


if __name__ == '__main__':
    pytest.main([])
