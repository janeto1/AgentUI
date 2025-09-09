# -*- coding: utf-8 -*-
# @Time : 2025/8/29
# @Author : ruanyf1
import pytest

from customer.page.Customer import Customer
from customer.page.CustomerSearch import CustomerSearch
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
