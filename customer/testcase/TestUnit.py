import allure
import pytest

from setting import *
from utils.BaseTool import file_path

"""
上架二手房源+挂牌委托
"""
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("测试")
@pytest.mark.usefixtures("customer_sale_no")
class TestUnit:

    @pytest.mark.parametrize("customer_sale_no", [{"phone": "13564061202"}],
                             indirect=True)
    def test_check_common_entrust(self, customer_sale_no) -> None:
        """
        单元测试
        """
        print(customer_sale_no)
