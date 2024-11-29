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
from property.page.WorkFlow import WorkFlow
from utils.ReMatch import match_value
from setting import *
from playwright.sync_api import Page
from utils.YamlParse import YamlParse as yp
from utils.BaseTool import file_path

"""
房源上架
"""


@allure.feature("房源上架")
class PropertyUpShelf:

    def __init__(self, page: Page):
        self.login = Login(page)
        self.proSearch = PropertySearch(page)
        self.proDetail = PropertyDetail(page)
        self.flow = WorkFlow(page)
        self.case_sale = yp.read_yaml(file_path('property', 'data', 'DataPropertyUpShelf.yaml'), 'propertyUpShelf')
        self.case_rent = yp.read_yaml(file_path('property', 'data', 'DataPropertyUpShelf.yaml'), 'rentUpShelf')

    def sale_property_upshelf(self, ) -> None:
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
        with allure.step("经纪人打开二手无效房源"):
            agentLoginPage = self.login.agent_login(AGENT_ACCT, AGENT_PWD, AGENT_ENV_URL)
            self.proSearch.click_property_title('房源管理')
        with allure.step("经纪人选择第一套房源，完善号码信息"):
            self.proSearch.select_property_list(index=0, menu_name='全部房源')
            self.proSearch.select_invalid_property()
            newPage = self.proSearch.choice_first_property()
            self.proDetail.property_phone_manage(newPage, PHONE)
        with allure.step("经纪人从接口获取室号、楼盘名称"):
            currUrl = self.login.get_curr_url(newPage)
            pattern = r'roomNo=(R[0-9]+)'
            roomNo = match_value(pattern, currUrl)
            headers = self.login.api_headers(newPage, 'agent')
            estateName = (self.proDetail.api_scan_detail(headers, roomNo)).get('estateName')
        with allure.step("经纪人填写上架房源信息并提交流程"):
            upShelfPage = self.proDetail.choice_property_upshelf('出售上架', newPage)
            listPrice = self.case_sale['listPrice']
            bottomPrice = self.case_sale['bottomPrice']
            self.proDetail.submit_property_upshelf(upShelfPage, listPrice, bottomPrice)
            self.login.logout_agent(AGENT_NAME, newPage)
        with allure.step("店长审批上架二手房源"):
            shopLoginPage = self.login.agent_login(AGENT_SHOP_ACCT, AGENT_SHOP_PWD, AGENT_ENV_URL)
            shopPage = self.flow.home_position()
            headers = self.login.api_headers(shopPage, 'agent')
            flowDetailPage = self.flow.search_todo_flow_common(shopPage, AGENT_NAME, estateName)
            self.flow.submit_flow_upshelf(newPage=flowDetailPage)
            time.sleep(3)  # 等待数据回写至ES
            propertyList = self.proSearch.api_property_search(headers=headers, roomNo=roomNo, tradeType=1)
            assert len(propertyList) == 1  # 断言新增房源成功
            propertyEffectiveNo = propertyList[0]['propertyEffectiveNo']
            print(f"成功打印房源编号{propertyEffectiveNo}")
            self.login.logout_agent(AGENT_SHOP_NAME, shopPage)
            return propertyEffectiveNo

    def rent_property_upshelf(self, ) -> None:
        """
        上架整租房源
        :param login:
        :param case_data:
        :param property_search:
        :param property_detail:
        :param flow:
        :return:
        """
        with allure.step("经纪人打开租赁无效房源"):
            agentLoginPage = self.login.agent_login(AGENT_ACCT, AGENT_PWD, AGENT_ENV_URL)
            self.proSearch.click_property_title('房源管理')
            self.proSearch.click_property_title('租赁房源')
        with allure.step("经纪人选择第一套房源，完善号码信息"):
            self.proSearch.select_property_list(index=1, menu_name='全部房源')
            self.proSearch.select_invalid_property()
            newPage = self.proSearch.choice_first_property()
            self.proDetail.property_phone_manage(newPage, PHONE)
        with allure.step("经纪人从接口获取室号、楼盘名称"):
            currUrl = self.login.get_curr_url(newPage)
            pattern = r'roomNo=(R[0-9]+)'
            roomNo = match_value(pattern, currUrl)
            headers = self.login.api_headers(newPage, 'agent')
            estateName = (self.proDetail.api_scan_detail(headers, roomNo)).get('estateName')
        with allure.step("经纪人填写上架房源信息并提交流程"):
            upShelfPage = self.proDetail.choice_property_upshelf('出租上架', newPage)
            rentPrice = self.case_sale['rentPrice']
            self.proDetail.submit_rent_upshelf(upShelfPage, rentPrice, 'rent')
            self.login.logout_agent(AGENT_NAME, agentLoginPage)
        with allure.step("店长审批上架租赁房源"):
            shopLoginPage = self.login.agent_login(AGENT_SHOP_ACCT, AGENT_SHOP_PWD, AGENT_ENV_URL)
            shopPage = self.flow.home_position()
            headers = self.login.api_headers(shopPage, 'agent')
            flowDetailPage = self.flow.search_todo_flow_common(shopPage, AGENT_NAME, estateName)
            self.flow.submit_flow_upshelf(newpage=flowDetailPage)
            time.sleep(10)  # 等待数据回写至ES
            propertyList = self.proSearch.api_property_search(headers=headers, roomNo=roomNo, tradeType=2)
            assert len(propertyList) == 1  # 断言新增房源成功
            propertyEffectiveNo = propertyList[0]['propertyEffectiveNo']
            print(f"成功打印房源编号{propertyEffectiveNo}")
            self.login.logout_agent(AGENT_SHOP_NAME, shopLoginPage)
            return propertyEffectiveNo

    def single_property_upshelf(self, ) -> None:
        """
        上架合租房源
        :param login:
        :param case_data:
        :param property_search:
        :param property_detail:
        :param flow:
        :return:
        """
        with allure.step("经纪人打开租赁无效房源"):
            agentLoginPage = self.login.agent_login(AGENT_ACCT, AGENT_PWD, AGENT_ENV_URL)
            self.proSearch.click_property_title('房源管理')
            self.proSearch.click_property_title('租赁房源')
        with allure.step("经纪人选择第一套房源，完善号码信息"):
            self.proSearch.select_property_list(index=1, menu_name='全部房源')
            self.proSearch.select_invalid_property()
            newPage = self.proSearch.choice_first_property()
            self.proDetail.property_phone_manage(newPage, PHONE)
        with allure.step("经纪人从接口获取室号、楼盘名称"):
            currUrl = self.login.get_curr_url(newPage)
            pattern = r'roomNo=(R[0-9]+)'
            roomNo = match_value(pattern, currUrl)
            headers = self.login.api_headers(newPage, 'agent')
            estateName = (self.proDetail.api_scan_detail(headers, roomNo)).get('estateName')
        with allure.step("经纪人填写上架房源信息并提交流程"):
            upShelfPage = self.proDetail.choice_property_upshelf('出租上架', newPage)
            rentPrice = self.case_sale['rentPrice']
            self.proDetail.submit_rent_upshelf(upShelfPage, rentPrice, 'single')
            self.login.logout_agent(AGENT_NAME, agentLoginPage)
        with allure.step("店长审批上架租赁房源"):
            shopLoginPage = self.login.agent_login(AGENT_SHOP_ACCT, AGENT_SHOP_PWD, AGENT_ENV_URL)
            shopPage = self.flow.home_position()
            headers = self.login.api_headers(shopPage, 'agent')
            flowDetailPage = self.flow.search_todo_flow_common(shopPage, AGENT_NAME, estateName)
            self.flow.submit_flow_upshelf(newpage=flowDetailPage)
            time.sleep(10)  # 等待数据回写至ES
            propertyList = self.proSearch.api_property_search(headers=headers, roomNo=roomNo, tradeType=2)
            assert len(propertyList) == 1  # 断言新增房源成功
            propertyEffectiveNo = propertyList[0]['propertyEffectiveNo']
            print(f"成功打印房源编号{propertyEffectiveNo}")
            self.login.logout_agent(AGENT_SHOP_NAME, shopLoginPage)
            return propertyEffectiveNo


if __name__ == '__main__':
    pass
