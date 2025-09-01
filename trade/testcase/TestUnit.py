# -*- coding: utf-8 -*-
# @Time : 2025/8/31
# @Author : ruanyf1
"""
上架二手房源+挂牌委托
"""
import allure
import pytest


@allure.feature("测试")
@pytest.mark.usefixtures("td_customer_no")
class TestUnit:

    @pytest.mark.parametrize("td_customer_no", [{"phone": "15896321478"}],
                             indirect=True)
    def test_check_common_entrust(self, td_customer_no) -> None:
        """
        单元测试
        """
        print(td_customer_no)
