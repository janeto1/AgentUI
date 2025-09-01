# -*- coding: utf-8 -*-
# @Time : 2025/8/29
# @Author : ruanyf1
import pytest

from customer.page.Customer import Customer
from customer.page.CustomerSearch import CustomerSearch
from customer.testcase.AddCustomer import AddCustomer
from login.testcase.EmployeeCards import EmployeeCards
from property.testcase.PropertyUpshelf import PropertyUpShelf
from setting import P_AGENT_ACCT, P_AGENT_PWD, P_AGENT_NO, C_AGENT_ACCT, C_AGENT_PWD, C_AGENT_NO, PWD_ENTRY
from trade.page.AnYuanSearch import AnYuanSearch


@pytest.fixture(scope="class")
def anyuan(page):
    """
    初始化案源信息
    :param page:
    :return:
    """
    return AnYuanSearch(page)


@pytest.fixture(scope="class")
def customer(page):
    """
    初始化客源详情
    :param page:
    :return:
    """
    return Customer(page)


@pytest.fixture(scope="class")
def custSearch(page):
    """
    初始化客源查询
    :param page:
    :return:
    """
    return CustomerSearch(page)


@pytest.fixture(scope="class")
def td_property_no(page):
    """
    房源编号
    :param page:
    :return:
    """
    employee = EmployeeCards(page)
    employees = employee.employee_cards(user=P_AGENT_ACCT, pwd=PWD_ENTRY, empNo=P_AGENT_NO)
    property = PropertyUpShelf(page=page)
    yield from property.sale_property_upshelf(employees)


@pytest.fixture(scope="class")
def td_customer_no(page, request):
    """
    客源编号
    :param page:
    :return:
    """
    params = getattr(request, 'param', {})
    phone = params.get('phone')
    employee = EmployeeCards(page)
    employees = employee.employee_cards(user=C_AGENT_ACCT, pwd=PWD_ENTRY, empNo=C_AGENT_NO)
    customer = AddCustomer(page=page)
    yield from customer.add_sale_customer(phone, employees)


