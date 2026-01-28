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
        self.employee = EmployeeCards(page)
        self.case_sale = yp.read_yaml(file_path('property', 'data', 'DataPropertyUpShelf.yaml'), 'propertyUpShelf')
        self.case_rent = yp.read_yaml(file_path('property', 'data', 'DataPropertyUpShelf.yaml'), 'rentUpShelf')

    def sale_property_upshelf(self, employee: AgentInfo = None) -> None:
        """
        买卖房源上架
        :param employee:  支持函数调用、默认取配置值
        :return:
        """

        with allure.step("1.无效盘上架"):
            loginPage = self.login.agent_login(employee.agentAcct, employee.agentPwd, HOME_ENV_URL)
            self.proSearch.select_by_text(loginPage, "房源管理")

        with allure.step("2.完善号码信息"):
            self.proSearch.select_property_list(index=0, menu_name="全部房源")
            self.proSearch.select_invalid_property()
            newPage = self.proSearch.choice_first_property()
            self.proDetail.property_phone_manage(newPage, self.case_sale['phone'])

        with allure.step("3.经纪人提交上架百分百"):
            upShelfPage = self.proDetail.choice_property_upshelf("出售上架", newPage)
            listPrice = self.case_sale['listPrice']
            bottomPrice = self.case_sale['bottomPrice']
            self.proDetail.submit_property_upshelf(upShelfPage, "上架", image_path, listPrice, bottomPrice)
            currUrl = self.login.get_curr_url(upShelfPage)
            pattern = r'propertyEffectiveNo=([^&]*)'
            propertyEffectiveNo = match_url_value(pattern, currUrl)
            DataHandler.write_data_to_file('property', propertyEffectiveNo, '二手房上架')

        with allure.step("4.关闭操作页面"):
            self.login.close_page(newPage)
            self.login.logout_agent(employee.agentName, upShelfPage)
            self.login.close_page(upShelfPage)

        with allure.step("5.店长审核"):
            shopPage = self.login.agent_login(employee.shopAcct, employee.shopPwd, HOME_ENV_URL)
            self.proSearch.select_property_byNo(propertyEffectiveNo, "买卖", "待确认")
            shopPageAudit = self.proSearch.choice_first_property()
            self.proDetail.audit_property(shopPageAudit, "上架")
            headers = self.login.api_headers(shopPageAudit, "agent")
            time.sleep(3)  # 等待数据回写至ES

        with allure.step("6.检查房源"):
            propertyList = self.proSearch.api_property_search(headers=headers, propertyEffectiveNo=propertyEffectiveNo,
                                                              tradeType=1)
            assert len(propertyList) == 1  # 断言新增房源成功
            self.login.logout_agent(employee.shopName, shopPageAudit)
            self.login.close_page(shopPageAudit)
            self.login.close_page(shopPage)
            return propertyEffectiveNo

    def rent_property_upshelf(self, employee: AgentInfo = None) -> None:
        """
        租赁房源上架
        :param employee:  支持函数调用、默认取配置值
        :return:
        """
        with allure.step("1.无效盘上架"):
            loginPage = self.login.agent_login(employee.agentAcct, employee.agentPwd, HOME_ENV_URL)
            self.proSearch.select_by_text(loginPage, '房源管理')
            loginPage.wait_for_timeout(timeout=1000)
            self.proSearch.select_by_text(loginPage, '租赁房源')

        with allure.step("2.完善号码信息"):
            self.proSearch.select_property_list(index=1, menu_name='全部房源')
            self.proSearch.select_invalid_property()
            newPage = self.proSearch.choice_first_property()
            self.proDetail.property_phone_manage(newPage, self.case_rent['phone'])

        with allure.step("3.经纪人提交上架百分百"):
            upShelfPage = self.proDetail.choice_property_upshelf('出租上架', newPage)
            listPrice = self.case_rent['listPrice']
            bottomPrice = self.case_rent['bottomPrice']
            self.proDetail.submit_rent_upshelf(upShelfPage, listPrice, bottomPrice, '整租', image_path)
            currUrl = self.login.get_curr_url(upShelfPage)
            pattern1 = r'propertyEffectiveNo=([^&]*)'
            pattern2 = r'propertyLeaseNo=([^&]*)'
            propertyEffectiveNo = match_url_value(pattern1, currUrl)
            propertyLeaseNo = match_url_value(pattern2, currUrl)
            DataHandler.write_data_to_file('property', propertyEffectiveNo, '租赁房上架')

        with allure.step("4.关闭操作页面"):
            self.login.close_page(newPage)
            self.login.logout_agent(employee.agentName, upShelfPage)
            self.login.close_page(upShelfPage)

        with allure.step("5.店长审核"):
            shopPage = self.login.agent_login(employee.shopAcct, employee.shopPwd, HOME_ENV_URL)
            self.proSearch.select_property_byNo(propertyEffectiveNo, "租赁", "待确认")
            shopPageAudit = self.proSearch.choice_first_property()
            self.proDetail.audit_property(shopPageAudit, "上架")
            headers = self.login.api_headers(shopPageAudit, "agent")
            time.sleep(3)  # 等待数据回写至ES

        with allure.step("6.检查房源"):
            propertyList = self.proSearch.api_property_search(headers=headers, propertyEffectiveNo=propertyEffectiveNo,
                                                              tradeType=2)
            assert len(propertyList) == 1  # 断言新增房源成功
            print(f"成功打印房源编号: {propertyEffectiveNo}")
            self.login.logout_agent(employee.shopName, shopPageAudit)
            self.login.close_page(shopPageAudit)
            self.login.close_page(shopPage)
        return propertyEffectiveNo

    # def single_property_upshelf(self, ) -> None:
    #     """
    #     上架合租房源
    #     :param login:
    #     :param case_data:
    #     :param property_search:
    #     :param property_detail:
    #     :param flow:
    #     :return:
    #     """
    #     with allure.step("经纪人打开租赁无效房源"):
    #         agentLoginPage = self.login.agent_login(AGENT_ACCT, AGENT_PWD, HOME_ENV_URL)
    #         self.proSearch.click_property_title('房源管理')
    #         self.proSearch.click_property_title('租赁房源')
    #     with allure.step("经纪人选择第一套房源，完善号码信息"):
    #         self.proSearch.select_property_list(index=1, menu_name='全部房源')
    #         self.proSearch.select_invalid_property()
    #         newPage = self.proSearch.choice_first_property()
    #         self.proDetail.property_phone_manage(newPage, PHONE)
    #     with allure.step("经纪人从接口获取室号、楼盘名称"):
    #         currUrl = self.login.get_curr_url(newPage)
    #         pattern = r'roomNo=(R[0-9]+)'
    #         roomNo = match_value(pattern, currUrl)
    #         headers = self.login.api_headers(newPage, 'agent')
    #         estateName = (self.proDetail.api_scan_detail(headers, roomNo)).get('estateName')
    #     with allure.step("经纪人填写上架房源信息并提交流程"):
    #         upShelfPage = self.proDetail.choice_property_upshelf('出租上架', newPage)
    #         rentPrice = self.case_sale['rentPrice']
    #         self.proDetail.submit_rent_upshelf(upShelfPage, rentPrice, 'single')
    #         self.login.logout_agent(AGENT_NAME, agentLoginPage)
    #     with allure.step("店长审批上架租赁房源"):
    #         shopLoginPage = self.login.agent_login(AGENT_SHOP_ACCT, AGENT_SHOP_PWD, HOME_ENV_URL)
    #         shopPage = self.flow.home_position()
    #         headers = self.login.api_headers(shopPage, 'agent')
    #         flowDetailPage = self.flow.search_todo_flow_common(shopPage, AGENT_NAME, estateName)
    #         self.flow.submit_flow_upshelf(newpage=flowDetailPage)
    #         time.sleep(10)  # 等待数据回写至ES
    #         propertyList = self.proSearch.api_property_search(headers=headers, roomNo=roomNo, tradeType=2)
    #         assert len(propertyList) == 1  # 断言新增房源成功
    #         propertyEffectiveNo = propertyList[0]['propertyEffectiveNo']
    #         print(f"成功打印房源编号{propertyEffectiveNo}")
    #         self.login.logout_agent(AGENT_SHOP_NAME, shopLoginPage)
    #         return propertyEffectiveNo


if __name__ == '__main__':
    pass
