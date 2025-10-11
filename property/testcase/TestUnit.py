import allure
import pytest

from login.page.model import AgentInfo
from setting import *
from utils.BaseTool import file_path

"""
上架二手房源+挂牌委托
"""
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("增加测试测试123-feature提交变更")
class TestUnit:

    @pytest.mark.run(order=1)
    def test_unit_case(self, property_efftive_no,property_rent_no) -> None:
        print(property_efftive_no)
        print(property_rent_no)
        print(123)
