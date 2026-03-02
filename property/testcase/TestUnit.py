import allure
import pytest

from login.page.model import AgentInfo
from setting import *
from utils.BaseTool import file_path
from utils.YamlParse import YamlParse as yp

"""
上架二手房源+挂牌委托
"""
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("增加测试测试123-feature提交变更")
class TestUnit:

    # @pytest.mark.P4
    def test_vip_entrust1(self,
                          property_efftive_no
                          ) -> None:
        pass

