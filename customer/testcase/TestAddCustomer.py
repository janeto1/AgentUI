# -*- coding: utf-8 -*-
# @Time : 2025/10/22
# @Author : ruanyf1
"""
经纪人录入客源
"""
import allure
import pytest


@allure.feature("录入客源")
class TestAddCustomer:

    @pytest.mark.P1
    @allure.story("经纪人-录入求购客源")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.run(order=1)
    @pytest.mark.parametrize("customer_sale_no",
                             [{"phone": "13611677664"}],
                             indirect=True)
    def test_add_sale_customer(self, customer_sale_no):
        """
        录入客源
        :param customer_sale_no:
        :return:
        """
        with allure.step("执行客源录入"):
            pass

    @pytest.mark.P1
    @allure.story("经纪人-录入求租客源")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.run(order=2)
    @pytest.mark.parametrize("customer_sale_no",
                             [{"phone": "13917965400"}],
                             indirect=True)
    def test_add_rent_customer(self, customer_sale_no):
        """
        录入客源
        :param customer_sale_no:
        :return:
        """
        with allure.step("执行客源录入"):
            pass
