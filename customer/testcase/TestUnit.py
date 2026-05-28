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

    # @pytest.mark.P4
    @pytest.mark.parametrize("customer_rent_no",
                             [{"phone": "18916518509"},
                              {"phone": "13601916519"},
                              {"phone": "17717538965"}
                              # {"phone": "17721045671"},
                              # {"phone": "13764303880"
                              ],
                             indirect=True)
    def test_agent_customer_detail(self,
                                   customer_rent_no):
        """
        客源详情P0用例
        :param login:
        :param custSearch:
        :param custEmployee:
        :return:
        """
        print(customer_rent_no)
