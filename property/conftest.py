# -*- coding: utf-8 -*-
# @Time : 2024/4/15 20:11
# @Author : ruanyf1
import pytest

from property.page.EstateManager import EstateManager
from property.page.PropertyDetail import PropertyDetail
from property.page.PropertySearch import PropertySearch
from property.page.PropertyFlow import PropertyFlow


@pytest.fixture(scope="class")
def proDetail(page):
    """
    初始化房源详情对象
    :param page:
    :return:
    """
    return PropertyDetail(page)


@pytest.fixture(scope="class")
def proSearch(page):
    """
    初始化房源搜索对象
    :param page:
    :return:
    """
    return PropertySearch(page)


@pytest.fixture(scope="class")
def proFlow(page):
    """
    初始化房源流程方法
    :param page:
    :return:
    """
    return PropertyFlow(page)


@pytest.fixture(scope="class")
def estateMan(page):
    """
    初始化全部楼盘
    :param page:
    :return:
    """
    return EstateManager(page)
