# -*- coding: utf-8 -*-
# @Time : 2025/10/22
# @Author : ruanyf1
"""
经纪人录入客源
"""
import allure
import pytest

from setting import CUST_PHONE_ADD_SALE, CUST_PHONE_ADD_RENT


@allure.feature("录入客源")
class TestAddCustomer:

    @pytest.mark.P1
    @allure.story("经纪人-录入求购客源")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.parametrize("customer_sale_no",
                             [{"phone": CUST_PHONE_ADD_SALE}],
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
    @pytest.mark.parametrize("customer_rent_no",
                             [{"phone": CUST_PHONE_ADD_RENT}],
                             indirect=True)
    def test_add_rent_customer(self, customer_rent_no):
        """
        录入客源
        :param customer_sale_no:
        :return:
        """
        with allure.step("执行客源录入"):
            pass
