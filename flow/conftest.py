# -*- coding: utf-8 -*-
# @Time : 2025/9/11
# @Author : ruanyf1
import pytest
from allure_commons import fixture

from flow.page.FlowCenter import FlowCenter


@pytest.fixture(scope="class")
def flowCenter(page):
    """
    初始化案源信息
    :param page:
    :return:
    """
    return FlowCenter(page)
