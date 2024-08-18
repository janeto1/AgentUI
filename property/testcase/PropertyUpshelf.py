# -*- coding: utf-8 -*-
# @Time : 2024/4/16 15:46
# @Author : ruanyf1
import os
import time

import allure
from login.page.Login import Login
from property.page.PropertyDetail import PropertyDetail
from property.page.PropertySearch import PropertySearch
from property.page.WorkFlow import WorkFlow
from utils.ReMatch import match_value
from setting import *
from playwright.sync_api import Page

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

    def sale_property_upshelf(self, ):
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
            self.login.agent_login_resbility(AGENT_ACCT, AGENT_PWD, AGENT_ENV_URL)
            self.proSearch.click_property_title('房源管理')
        with allure.step("选择第一套房源，完善号码信息"):
            self.proSearch.select_all_property(0)
            self.proSearch.select_invalid_property()
            newPage = self.proSearch.choice_first_property()
            self.proDetail.property_phone_manage(newPage, PHONE)
        with allure.step("从接口获取室号、楼盘名称"):
            currUrl = self.login.get_curr_url(newPage)
            pattern = r'roomNo=(R[0-9]+)'
            roomNo = match_value(pattern, currUrl)
            headers = self.login.api_headers(newPage, 'agent')
            estateName = (self.proDetail.api_scan_detail(headers, roomNo)).get('estateName')
        with allure.step("填写上架房源信息并提交流程"):
            upShelfPage = self.proDetail.sale_property_upshelf('出售上架', newPage)
            self.proDetail.submit_property_upshelf('sale', upShelfPage)
            self.login.logout_agent(newPage)
        with allure.step("店长审批上架二手房源"):
            self.login.shop_login_resbility(AGENT_SHOP_ACCT, AGENT_SHOP_PWD, AGENT_ENV_URL)
            shopPage = self.flow.home_position()
            headers = self.login.api_headers(shopPage, 'agent')
            flowDetailPage = self.flow.search_todo_flow_common(shopPage, AGENT_NAME, estateName)
            self.flow.submit_flow_upshelf(newPage=flowDetailPage)
            time.sleep(10)  # 等待数据回写至ES
            propertyList = self.proSearch.api_property_search(headers=headers, roomNo=roomNo)
            records = propertyList['data']['records']
            assert len(records) == 1  # 断言新增房源成功
            propertyEffectiveNo = records[0]['propertyEffectiveNo']
            print(f"成功打印房源编号{propertyEffectiveNo}")
            self.login.logout_agent(shopPage)
            return propertyEffectiveNo


if __name__ == '__main__':
    pass
