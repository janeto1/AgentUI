# -*- coding: utf-8 -*-
# @Time : 2024/6/12 14:28
# @Author : ruanyf1
import allure
import pytest
from login.page.Login import Login
from property.page.PropertyDetail import PropertyDetail
from property.page.PropertySearch import PropertySearch
from property.page.ManagerPage import ManagerPage
from property.page.WorkFlow import WorkFlow
from utils.BaseTool import file_path
from setting import *

"""
房源发布外网：上架二手房源+房源验真+房源实勘+房源发布 -- 20260112 暂时不用
"""


@allure.feature("发布二手房源")
class TestSalePublish:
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
    def managerPage(self, page):
        """
        初始化管理后台页面
        :param page:
        :return:
        """
        return ManagerPage(page)

    @pytest.fixture(scope="class")
    def flow(self, page):
        """
        初始化流程方法
        :param page:
        :return:
        """
        return WorkFlow(page)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("二手房源发布")
    @pytest.mark.run(order=2)
    def test_publish_by_sale(self, login, proSearch, proDetail, managerPage, flow, property_efftive_no
                             ) -> None:
        """
        经纪人二手房源发布
        :param login: 登录
        :param proSearch: 房源查询
        :param proDetail: 房源详情
        :param proEntrust: 委托流程
        :return:
        """
        # todo 注：方法需要重新写，结构重构了
        image_path = file_path('property', 'data', 'upload.png')
        with allure.step("经纪人空间：经纪人我的房源列表，根据房源编号搜索，选择第一套房源"):
            loginPage = login.agent_login_resbility('AGENT_ACCT', 'AGENT_PWD', HOME_ENV_URL)
            proSearch.navigate_to_property_management(loginPage)
            proSearch.select_my_property()
            proSearch.select_property_byNo(property_efftive_no)
            newPage = proSearch.choice_first_property()

        with allure.step("经纪人空间：经纪人对发布房源进行验真"):
            headers = login.api_headers(newPage, 'agent')
            proDetail.property_verify(newPage, headers, property_efftive_no)

        with allure.step("经纪人空间：经纪人发起实勘管理-预约实勘"):
            proDetail.start_picture_flow(newPage)
            proDetail.close_page(newPage)
            login.logout_agent('AGENT_NAME', newPage)

        with allure.step("管理后台：摄影师确认VR任务"):
            login.manager_login(MANAGER_PHOTOGRAPHER, MANAGER_PHOTOGRAPHER_PWD, 'MANAGER_ENV_URL')
            vrcode = managerPage.confirm_picture_task(property_efftive_no)

        with allure.step("外部服务接口：mock vr任务回传"):
            # vrcode = 'VR202408110008'
            managerPage.api_vr_confirm(vrcode)

        with allure.step("管理后台：摄影师发起上传照片流程"):
            flow.manager_upload_pictures_flow(image_path, property_efftive_no)
            managerPage.logout_manager()

        with allure.step("管理后台：电子商务部审批"):
            login.manager_login('MANAGER_OP', 'MANAGER_OP_PWD', 'MANAGER_ENV_URL')
            mgFlowDetailPage = flow.manager_flow_center(property_efftive_no)
            flow.manager_submit_vr_flow(mgFlowDetailPage, '电子商务部审批')

        with allure.step("经纪人空间：编辑房源发布条件"):
            loginPage = login.agent_login_resbility('AGENT_ACCT', 'AGENT_PWD', HOME_ENV_URL)
            proSearch.navigate_to_property_management(loginPage)
            proSearch.select_my_property()
            proSearch.select_property_byNo(property_efftive_no)
            newPage = proSearch.choice_first_property()
            proDetail.edit_publish_message(newPage)

        with allure.step("经纪人空间：发布房源至外网"):
            proDetail.publish_by_sale(newPage)
            login.logout_agent('AGENT_NAME', newPage)


if __name__ == '__main__':
    pytest.main([])
