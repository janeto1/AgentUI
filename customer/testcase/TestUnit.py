import allure
import pytest

from login.page.model import AgentInfo
from setting import *
from utils.BaseTool import file_path

"""
上架二手房源+挂牌委托
"""
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("测试")
class TestUnit:

    @pytest.mark.P1
    @pytest.mark.parametrize("customer_sale_no",
                             [{"phone": "18121316513"}],
                             indirect=True)
    def test_agent_customer_detail(self,
                                   customer_sale_no):
        """
        客源详情P0用例
        :param login:
        :param custSearch:
        :param custEmployee:
        :return:
        """
        print(customer_sale_no)
