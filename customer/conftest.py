# -*- coding: utf-8 -*-
# @Time : 2024/4/15 20:11
# @Author : ruanyf1

import pytest

from customer.page.CustomerDetail import CustomerDetail
from customer.page.CustomerSearch import CustomerSearch


@pytest.fixture(scope="class")
def custSearch(page):
    """
    初始化客源查询
    :param page:
    :return:
    """
    return CustomerSearch(page)


@pytest.fixture(scope="class")
def custDetail(page):
    """
    初始化客源查询
    :param page:
    :return:
    """
    return CustomerDetail(page)
