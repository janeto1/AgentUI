import allure
import pytest

from setting import *
from utils.BaseTool import file_path

"""
上架二手房源+挂牌委托
"""
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("测试")
class TestUnit:

    @pytest.mark.parametrize("customer_sale_no", [{"phone": "13901778162"},{"phone": "18918162639"},{"phone": "13901702002"}],
                             indirect=True)
    def test_check_common_entrust(self, customer_sale_no) -> None:
        """
        单元测试
        """
        print(customer_sale_no)
