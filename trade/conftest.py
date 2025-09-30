# -*- coding: utf-8 -*-
# @Time : 2025/8/29
# @Author : ruanyf1
import pytest

from customer.page.Customer import Customer
from customer.page.CustomerSearch import CustomerSearch
from property.page.PropertyFlow import PropertyFlow
from trade.page.AnYuanDetail import AnYuanDetail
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
def anyuanDetail(page):
    """
    初始化案源信息
    :param page:
    :return:
    """
    return AnYuanDetail(page)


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
def proFlow(page):
    """
    初始化房源流程方法
    :param page:
    :return:
    """
    return PropertyFlow(page)
