# -*- coding: utf-8 -*-
# @Time : 2024/4/16 15:46
# @Author : ruanyf1
import time
import allure
from login.page.HomePage import HomePage
from login.page.Login import Login
from login.page.model import AgentInfo
from login.testcase.EmployeeCards import EmployeeCards
from property.page.PropertyDetail import PropertyDetail
from property.page.PropertySearch import PropertySearch
from utils.DataHanding import DataHandler
from utils.ReMatch import match_value
from setting import *
from playwright.sync_api import Page
from utils.YamlParse import YamlParse as yp
from utils.BaseTool import file_path, match_url_value

"""
房源上架
"""

# 附件图片
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("房源上架")
class PropertyUpShelf:

    def __init__(self, page: Page):
        self.login = Login(page)
        self.homePage = HomePage(page)
        self.proSearch = PropertySearch(page)
        self.proDetail = PropertyDetail(page)
        self.employee = EmployeeCards()
        self.case_sale = yp.read_yaml(file_path('property', 'data', 'DataPropertyUpShelf.yaml'), 'propertyUpShelf')
        self.case_rent = yp.read_yaml(file_path('property', 'data', 'DataPropertyUpShelf.yaml'), 'rentUpShelf')

    def sale_property_upshelf(self, employee: AgentInfo = None, responsbility: bool = False) -> str:
        """
        买卖房源上架
        :param employee:  支持函数调用、默认取配置值
        :return:
        """

        with allure.step("1.无效盘上架"):
            loginPage = self.login.agent_login(employee.agentAcct, employee.agentPwd, employee.agentRole)
            self.proSearch.select_by_text(loginPage, "房源管理")
            # 统一处理房源弹框
            self.login.close_popup(loginPage, "Close")

        with allure.step("2.完善号码信息"):
            self.proSearch.select_property_list(index=0, menu_name="全部房源")
            self.proSearch.select_invalid_property("买卖", responsbility)
            newPage = self.proSearch.choice_first_property()
            self.proDetail.property_phone_manage(newPage, PROPERTY_PHONE)

        with allure.step("3.经纪人提交上架百分百"):
            upShelfPage = self.proDetail.choice_property_upshelf("出售上架", newPage)
            listPrice = self.case_sale['listPrice']
            bottomPrice = self.case_sale['bottomPrice']
            self.proDetail.submit_property_upshelf(upShelfPage, "上架", image_path, listPrice, bottomPrice)
            currUrl = self.login.get_curr_url(upShelfPage)
            pattern = r'propertyEffectiveNo=([^&]*)'
            propertyEffectiveNo = match_url_value(pattern, currUrl)
            DataHandler.write_data_to_file('property', propertyEffectiveNo, '二手房上架')

        with allure.step("4.检查房源"):
            headers = self.login.api_headers(upShelfPage, "agent")
            time.sleep(3)  # 等待数据回写至ES
            propertyList = self.proSearch.api_property_search(headers=headers, propertyEffectiveNo=propertyEffectiveNo,
                                                              tradeType=1)
            assert len(propertyList) == 1  # 断言新增房源成功

        with allure.step("5.关闭操作页面"):
            self.login.close_popup(upShelfPage, "Close")
            self.login.logout_agent(employee.agentName, upShelfPage)
            self.login.close_page(upShelfPage)
            self.login.close_page(newPage)
            self.login.close_page(loginPage)

            # with allure.step("5.店长审核"):
            #     shopPage = self.login.agent_login(employee.shopAcct, employee.shopPwd, employee.shopRole)
            #     self.proSearch.select_property_byNo(propertyEffectiveNo, "买卖", "待确认")
            #     shopPageAudit = self.proSearch.choice_first_property()
            #     self.proDetail.audit_property(shopPageAudit, "上架")
            #     headers = self.login.api_headers(shopPageAudit, "agent")
            #     time.sleep(3)  # 等待数据回写至ES
            #
            # with allure.step("6.检查房源"):
            #     propertyList = self.proSearch.api_property_search(headers=headers, propertyEffectiveNo=propertyEffectiveNo,
            #                                                       tradeType=1)
            #     assert len(propertyList) == 1  # 断言新增房源成功
            #     self.login.logout_agent(employee.shopName, shopPageAudit)
            #     self.login.close_page(shopPageAudit)
            #     self.login.close_page(shopPage)
            return propertyEffectiveNo

    def rent_property_upshelf(self, trade_type: str, employee: AgentInfo = None) -> None:
        """
        租赁房源上架
        :param employee:  支持函数调用、默认取配置值
        :return:
        """
        with allure.step("1.无效盘上架"):
            loginPage = self.login.agent_login(employee.agentAcct, employee.agentPwd, employee.agentRole)
            self.proSearch.select_by_text(loginPage, '房源管理')
            # 统一处理房源弹框
            self.login.close_popup(loginPage, "Close")

            loginPage.wait_for_timeout(timeout=1000)
            self.proSearch.select_by_text(loginPage, '租赁房源')

        with allure.step("2.完善号码信息"):
            self.proSearch.select_property_list(index=1, menu_name='全部房源')
            self.proSearch.select_invalid_property("租赁")
            newPage = self.proSearch.choice_first_property()
            self.proDetail.property_phone_manage(newPage, PROPERTY_PHONE)

        with allure.step("3.经纪人提交上架百分百"):
            upShelfPage = self.proDetail.choice_property_upshelf('出租上架', newPage)
            listPrice = self.case_rent['listPrice']
            # bottomPrice = self.case_rent['bottomPrice']
            self.proDetail.submit_rent_upshelf(upShelfPage, listPrice, trade_type, image_path)
            currUrl = self.login.get_curr_url(upShelfPage)
            pattern1 = r'propertyEffectiveNo=([^&]*)'
            pattern2 = r'propertyLeaseNo=([^&]*)'
            propertyEffectiveNo = match_url_value(pattern1, currUrl)
            propertyLeaseNo = match_url_value(pattern2, currUrl)
            DataHandler.write_data_to_file('property', propertyEffectiveNo, '租赁房上架')

        with allure.step("4.检查房源"):
            headers = self.login.api_headers(upShelfPage, "agent")
            time.sleep(3)  # 等待数据回写至ES
            propertyList = self.proSearch.api_property_search(headers=headers, propertyEffectiveNo=propertyEffectiveNo,
                                                              tradeType=2)
            assert len(propertyList) == 1  # 断言新增房源成功

        with allure.step("4.关闭操作页面"):
            self.login.close_popup(upShelfPage, "Close")
            self.login.logout_agent(employee.agentName, upShelfPage)
            self.login.close_page(upShelfPage)
            self.login.close_page(newPage)
            self.login.close_page(loginPage)

        # with allure.step("5.店长审核"):
        #     shopPage = self.login.agent_login(employee.shopAcct, employee.shopPwd, employee.shopRole)
        #     self.proSearch.select_property_byNo(propertyEffectiveNo, "租赁", "待确认")
        #     shopPageAudit = self.proSearch.choice_first_property()
        #     self.proDetail.audit_property(shopPageAudit, "上架")
        #     headers = self.login.api_headers(shopPageAudit, "agent")
        #     time.sleep(3)  # 等待数据回写至ES
        #
        # with allure.step("6.检查房源"):
        #     propertyList = self.proSearch.api_property_search(headers=headers, propertyEffectiveNo=propertyEffectiveNo,
        #                                                       tradeType=2)
        #     assert len(propertyList) == 1  # 断言新增房源成功
        #     print(f"成功打印房源编号: {propertyEffectiveNo}")
        #     self.login.logout_agent(employee.shopName, shopPageAudit)
        #     self.login.close_page(shopPageAudit)
        #     self.login.close_page(shopPage)
        return propertyEffectiveNo

    def batch_sale_property_upshelf(self, count: int, employee: AgentInfo = None, responsbility: bool = False) -> list:
        """
        批量创建买卖房源
        :param count: 需要创建的房源数量
        :param employee: 经纪人信息
        :param responsbility: 是否责任盘
        :return: 房源编号列表
        """
        property_nos = []
        for i in range(count):
            with allure.step(f"批量创建第{i + 1}/{count}个二手房源"):
                property_no = self.sale_property_upshelf(employee, responsbility)
                property_nos.append(property_no)
                print(f"已创建第{i + 1}个房源，编号: {property_no}")
        return property_nos

    def batch_rent_property_upshelf(self, count: int, trade_type: str = '整租', employee: AgentInfo = None) -> list:
        """
        批量创建租赁房源
        :param count: 需要创建的房源数量
        :param trade_type: 租赁类型（整租/合租）
        :param employee: 经纪人信息
        :return: 房源编号列表
        """
        property_nos = []
        for i in range(count):
            with allure.step(f"批量创建第{i + 1}/{count}个租赁房源"):
                property_no = self.rent_property_upshelf(trade_type, employee)
                property_nos.append(property_no)
                print(f"已创建第{i + 1}个房源，编号: {property_no}")
        return property_nos


if __name__ == '__main__':
    pass
