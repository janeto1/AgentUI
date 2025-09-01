# -*- coding: utf-8 -*-
# @Time : 2025/8/28
# @Author : ruanyf1
import allure

from customer.page.Customer import Customer
from customer.page.CustomerSearch import CustomerSearch
from login.page.HomePage import HomePage
from login.page.Login import Login
from login.page.model import AgentInfo
from login.testcase.EmployeeCards import EmployeeCards
from setting import *
from playwright.sync_api import Page
from utils.YamlParse import YamlParse as yp
from utils.BaseTool import file_path


@allure.feature("新增客源")
class AddCustomer:

    def __init__(self, page: Page):
        self.login = Login(page)
        self.homePage = HomePage(page)
        self.cust = Customer(page)
        self.custSearch = CustomerSearch(page)
        self.employee = EmployeeCards(page)
        self.case_sale = yp.read_yaml(file_path('customer', 'data', 'DataCustomer.yaml'), 'saleCustomer')
        self.case_rent = yp.read_yaml(file_path('customer', 'data', 'DataCustomer.yaml'), 'rentCustomer')

    def add_sale_customer(self, phone: str = None, employee: AgentInfo = None) -> None:
        """
        新增买客
        :param phone: 电话信息
        :param employee: 经纪人信息
        :return:
        """
        with allure.step("1.准备数据"):
            if employee is None:
                employee = self.employee.employee_cards(user=PC_AGENT_ACCT, pwd=PWD_ENTRY, empNo=PC_AGENT_NO)
            custName = self.case_sale['name']
            custPhone = phone if phone else self.case_sale['phone']

        with allure.step("2.经纪人录入买卖客源"):
            agentLogin = self.login.agent_login(employee.agentAcct, employee.agentPwd, HOME_ENV_URL)
            result = self.cust.edit_customer_info(agentLogin, custName, custPhone)
            assert result == True
            self.login.logout_agent(employee.agentName, agentLogin)

        with allure.step("3.店长审核"):
            shopPage = self.login.agent_login(employee.shopAcct, employee.shopPwd, HOME_ENV_URL)
            self.homePage.home_pop_close(shopPage)
            self.custSearch.search_customer_byPhone(shopPage, custPhone)
            auditPage = self.custSearch.choice_first_customer(shopPage)
            customerNo = self.cust.audit_customer(auditPage)

        with allure.step("4.检查客源是否新增成功"):
            self.homePage.close_page(auditPage)
            self.custSearch.search_customer_byNo(customerNo)
            assert self.custSearch.check_customer_list(shopPage) > 0
            self.login.logout_agent(employee.shopName, shopPage)
        return customerNo

    def add_rent_customer(self, phone: str, employee: AgentInfo = None) -> None:
        """
        新增租客
        :param custome_info:接受参数调用，参数保持和data格式一致，无参读取data目录数据
        :return:
        """

        with allure.step("1.准备数据"):
            if employee is None:
                employee = self.employee.employee_cards(user=PC_AGENT_ACCT, pwd=PWD_ENTRY, empNo=PC_AGENT_NO)
            custName = self.case_rent['name']
            custPhone = phone if phone else self.case_rent['phone']

        with allure.step("1.经纪人录入租赁客源"):
            agentLogin = self.login.agent_login(employee.agentAcct, employee.agentPwd, HOME_ENV_URL)
            result = self.cust.edit_rent_customer_info(agentLogin, custName, custPhone)
            assert result == True
            self.login.logout_agent(employee.agentName, agentLogin)

        with allure.step("2.店长审核"):
            shopPage = self.login.agent_login(employee.shopAcct, employee.shopPwd, HOME_ENV_URL)
            self.homePage.home_pop_close(shopPage)
            self.custSearch.search_customer_byPhone(shopPage, custPhone)
            auditPage = self.custSearch.choice_first_customer(shopPage)
            customerNo = self.cust.audit_customer(auditPage)

        with allure.step("3.检查客源是否新增成功"):
            self.homePage.close_page(auditPage)
            self.custSearch.search_customer_byNo(customerNo)
            assert self.custSearch.check_customer_list(shopPage) > 0
            self.login.logout_agent(employee.shopName, shopPage)
        return customerNo
