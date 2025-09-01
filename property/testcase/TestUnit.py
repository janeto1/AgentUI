import allure
import pytest

from setting import *
from utils.BaseTool import file_path

"""
上架二手房源+挂牌委托
"""
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("测试")
@pytest.mark.usefixtures("customer_no")
class TestUnit:

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("单元测试")
    @pytest.mark.run(order=1)
    def test_check_common_entrust(self, customer_no) -> None:
        """
        检查列表、详情、权益人、委托记录标签展示是否正确
        :param login: 登录对象
        :param proSearch: 房源查询对象
        :param proDetail: 房源详情对象
        :param property_efftive_no: 房源编号
        :return:
        """
        print(customer_no)
