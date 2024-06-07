# -*- coding: utf-8 -*-
# @Time : 2024/4/16 15:46
# @Author : ruanyf1
import os
import allure
import pytest
from login.page.Login import Login
from property.page.PropertyDetail import PropertyDetail
from property.page.PropertySearch import PropertySearch
from property.page.WorkFlow import WorkFlow
from utils.YamlParse import YamlParse as yp
from setting import AGENT_ENV_URL

current_dir = os.path.dirname(os.path.abspath(__file__))
sibling_dir = os.path.join(current_dir, "..")
case_path = os.path.join(sibling_dir, "data", "DataPropertyUpShelf.yaml")


@allure.feature("二手房源上架")
class TestPropertyUpShelf:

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
    def todoFlow(self, page):
        return WorkFlow(page)

    @pytest.fixture(scope="class", params=yp.read_yaml(case_path, 'propertyUpShelf'))
    def caseData(self, request):
        """
        加载yaml测试数据
        :param request:
        :return:
        """
        return request.param

    @pytest.mark.skip
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人上架划盘内+无号码+无效二手房源")
    @pytest.mark.run(order=1)
    def test_sale_Upshelf(self, login, caseData, proSearch, proDetail, todoFlow) -> None:
        with allure.step("打开二手无效房源"):
            login.agentLoginResbility(caseData['agent'], caseData['agentPwd'], AGENT_ENV_URL)
            proSearch.click_property_title('房源管理')
        with allure.step("选择第一套房源，完善号码信息"):
            proSearch.select_all_property(0)
            proSearch.select_invalid_property()
            newPage = proSearch.choice_first_property()
            proDetail.property_phone_manage(newPage, caseData['phone'])
        with allure.step("填写上架房源信息并提交流程"):
            upShelfPage = proDetail.sale_property_upshelf('出售上架', newPage)
            proDetail.fill_property_upshelf('sale', upShelfPage)
            login.logoutAgent(newPage)
        with allure.step("店长审批上架二手房源"):
            login.shopLoginResbility(caseData['shop'], caseData['shopPwd'], AGENT_ENV_URL)
            shopPage = todoFlow.home_position()
            flowDetailPage = todoFlow.search_todo_flow_common(shopPage, caseData['flowApply'], caseData['flowSummary'])
            todoFlow.submit_flow_upshelf(flowDetailPage)
            login.logoutAgent(shopPage)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人上架划盘内+无号码+无效租赁房源")
    @pytest.mark.run(order=2)
    def test_rent_Upshelf(self, login, caseData, proSearch, proDetail, todoFlow) -> None:
        with allure.step("打开租赁无效房源"):
            login.agentLoginResbility(caseData['agent'], caseData['agentPwd'], AGENT_ENV_URL)
            proSearch.click_property_title('房源管理')
            proSearch.click_property_title('租赁房源')
        with allure.step("选择第一套房源，完善号码信息"):
            proSearch.select_all_property(1)
            proSearch.select_invalid_property()
            newPage = proSearch.choice_first_property()
            proDetail.property_phone_manage(newPage, caseData['phone'])
        with allure.step("填写上架房源信息并提交流程"):
            upShelfPage = proDetail.sale_property_upshelf('出租上架', newPage)
            proDetail.fill_property_upshelf('rent', upShelfPage)
            login.logoutAgent(newPage)
        with allure.step("店长审批上架租赁房源"):
            login.shopLoginResbility(caseData['shop'], caseData['shopPwd'], AGENT_ENV_URL)
            shopPage = todoFlow.home_position()
            flowDetailPage = todoFlow.search_todo_flow_common(shopPage, caseData['flowApply'], caseData['flowSummary'])
            todoFlow.submit_flow_upshelf(flowDetailPage)
            login.logoutAgent(shopPage)

    @pytest.mark.skip
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长审批上架二手房源")
    @pytest.mark.run(order=2)
    def test_sale_Upshelf_audit(self, login, caseData, todoFlow) -> None:
        with allure.step("店长审批房源上架流程"):
            login.shopLoginResbility(caseData['shop'], caseData['shopPwd'], AGENT_ENV_URL)
            shopPage = todoFlow.home_position()
            flowDetailPage = todoFlow.search_todo_flow_common(shopPage, caseData['flowApply'], caseData['flowSummary'])
            todoFlow.submit_flow_upshelf(flowDetailPage)
            todoFlow.close_flow_page(flowDetailPage)


if __name__ == '__main__':
    pytest.main([])
