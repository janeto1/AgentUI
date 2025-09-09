# -*- coding: utf-8 -*-
# @Time : 2025/8/31
# @Author : ruanyf1
"""
上架二手房源+挂牌委托
"""
import allure
import pytest


@allure.feature("测试")
@pytest.mark.usefixtures("customer_sale_no")
class TestUnit:

    @pytest.mark.parametrize("customer_sale_no", [{"phone": "13611677664"}],
                             indirect=True)
    def test_check_common_entrust(self, customer_sale_no) -> None:
        """
        单元测试
        """
        print(customer_sale_no)
